"""Algebric Syntax Tree"""
"""Define the structure that represents our language"""

from dataclasses import dataclass
from typing import Optional

class ASTBuilder:

    def __init__(self, tokens):
        self.tokens = tokens
        self.position = 0

    def advance(self):
        token = self.current()
        self.position += 1
        return token

    def current(self):
        if self.position >= len(self.tokens):
            raise ValueError("Unexpected end of token stream")

        return self.tokens[self.position]

    
    def build(self):
        """Define the General Structure Table name + instructions """
        # Consume PROGRAMME
        self.advance()
    
        # Extract program name
        program_name = self.advance().value
    
        # Consume SEMICOLON
        self.advance()
    
        instructions = []
    
        while self.current().type.name != "FIN":
            token_type = self.current().type.name
    
            if token_type == "CREATE":
                instructions.append(self.build_create())
    
            elif token_type == "INSERT":
                instructions.append(self.build_insert())
    
            elif token_type == "SELECT":
                instructions.append(self.build_select())
    
            else:
                raise ValueError(f"Unexpected token: {self.current()}")
    
        # Consume FIN
        self.advance()
        if self.current().type.name == "EOF":
            self.advance()
        else:
            raise ValueError("Expected EOF after FIN")
        return Program(program_name, instructions)


    def build_create(self):
        """Define The Create Specifications"""
        # Consume CREATE TABLE
        self.advance()  # CREATE
        self.advance()  # TABLE

        table_name = self.advance().value  # IDENTIFIER

        # Consume LPAREN
        self.advance()

        columns = []

        # Read the first column
        column_name = self.advance().value
        data_type = self.advance().type.name

        size = None

        # STRING requires a size
        if data_type == "STRING":
            self.advance()  # LBRACKET
            size = int(self.advance().value)  # INTEGER_LITERAL
            self.advance()  # RBRACKET

        columns.append(
            ColumnDefinition(column_name, data_type, size)
        )

        # Read additional columns
        while self.current().type.name == "COMMA":
            self.advance()  # COMMA

            column_name = self.advance().value
            data_type = self.advance().type.name

            size = None

            if data_type == "STRING":
                self.advance()  # LBRACKET
                size = int(self.advance().value)
                self.advance()  # RBRACKET

            columns.append(
                ColumnDefinition(column_name, data_type, size)
            )

        # Consume RPAREN and SEMICOLON
        self.advance()  # RPAREN
        self.advance()  # SEMICOLON

        return CreateTable(table_name, columns)


    def build_insert(self):
        """Define the Insert Specifications"""

        self.advance()  # INSERT
        self.advance()  # INTO

        table_name = self.advance().value

        self.advance()  # VALUES
        self.advance()  # LPAREN

        values = []

        # First value
        values.append(self.build_value())

        # Additional values
        while self.current().type.name == "COMMA":
            self.advance()  # COMMA
            values.append(self.build_value())

        self.advance()  # RPAREN
        self.advance()  # SEMICOLON

        return Insert(table_name, values)

    
    def build_value(self):
        token = self.advance()

        if token.type.name == "INTEGER_LITERAL":
            return Literal(int(token.value), "INTEGER")

        elif token.type.name == "REAL_LITERAL":
            return Literal(float(token.value), "REAL")

        elif token.type.name == "STRING_LITERAL":
            return Literal(token.value, "STRING")

        else:
            raise ValueError(f"Unexpected value: {token}")
        


    def build_select(self):
        """Build a SELECT instruction."""

        self.advance()  # SELECT

        columns = []

        # SELECT *
        if self.current().type.name == "STAR":
            self.advance()
            columns = "*"

        # SELECT column1, column2...
        else:
            columns.append(self.advance().value)

            while self.current().type.name == "COMMA":
                self.advance()  # COMMA
                columns.append(self.advance().value)

        self.advance()  # FROM

        table_name = self.advance().value

        condition = self.build_condition()

        self.advance()  # SEMICOLON

        return Select(table_name, columns, condition)

    def build_condition(self):
        """Build an optional WHERE condition."""

        if self.current().type.name == "WHERE":
            self.advance()  # WHERE

            attribute = self.advance().value

            operator = self.advance().value

            value = self.build_value()

            return Condition(attribute, operator, value)

        return None



@dataclass
class Program:
    name : str
    instructions : list[CreateTable | Insert | Select]

@dataclass
class ColumnDefinition:
    name : str
    data_type : str
    size: Optional[int] = None

@dataclass
class CreateTable:
    table_name: str
    columns: list[ColumnDefinition]

@dataclass
class Literal:
    value : object
    data_type: str    

@dataclass
class Insert:
    table_name: str
    values: list[Literal]

@dataclass
class Condition:
    attribute: str
    operator: str
    value: Literal

@dataclass
class Select:
    table_name: str
    columns: list[str] | str
    condition: Optional[Condition] = None