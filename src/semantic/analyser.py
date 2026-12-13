from src.AST.nodes import Program, CreateTable, Insert, Select, Literal
from .symbol_table import SymbolTable
from src.diagnostics.errors import (
    ErrorType,
    CompilerError,
    Diagnostic
)

class Analyzer:
    """Semantic Analyser"""
    def __init__(self, program: Program, diagnostics=None):
        self.program = program
        self.symbol_table = SymbolTable()
        self.diagnostics = diagnostics if diagnostics is not None else Diagnostic()

    def report_error(self, message):
        self.diagnostics.add_error(
            CompilerError(
                ErrorType.SEMANTIC,
                message
            )
        )
    
    def analyze(self):

        for instruction in self.program.instructions:

            if isinstance(instruction, CreateTable):
                self.CreateCheck(instruction)

            elif isinstance(instruction, Insert):
                self.InsertCheck(instruction)

            elif isinstance(instruction, Select):
                self.SelectCheck(instruction)

        return not self.diagnostics.has_errors()        

    def CreateCheck(self, instruction: CreateTable):
        # Check if the table exist already 
        if(self.symbol_table.table_exists(instruction.table_name)):
            self.report_error(
                f"Table '{instruction.table_name}' is already declared."
            )
            return
        #check column duplicate
        column_names = [column.name for column in instruction.columns]
        if len(column_names) != len(set(column_names)):
            self.report_error("Duplicate column declaration.")
            return
        # we add the table the symbol table 
        self.symbol_table.add_table(instruction.table_name , instruction.columns)  


    def InsertCheck(self, instruction: Insert):
        # Check whether the table exists
        if not self.symbol_table.table_exists(instruction.table_name):
            self.report_error(
                f"Table '{instruction.table_name}' is not declared."
            )
            return
        
        # Retrieve the table columns from the symbol tablee
        table = self.symbol_table.get_table(instruction.table_name)
        columns = list(table.values())

        # Check the number of values
        if len(instruction.values) != len(columns):
            self.report_error(
                f"Expected {len(columns)} values, "
                f"received {len(instruction.values)}."
            )
            return
    
        # 4. Check type compatibility
        for i, value in enumerate(instruction.values):
            if i >= len(columns):
                break

            column_type = columns[i]["type"]
            if value.data_type != column_type:
                self.report_error(
                    f"Type mismatch. Expected {column_type}, "
                    f"received {value.data_type}."
                )
                continue
    
            # 5. Check STRING size
            if column_type == "STRING":
                max_size = columns[i]["size"]
    
                if len(value.value) > max_size:
                    self.report_error(
                        f"String exceeds maximum size of {max_size}."
                    )


    def SelectCheck(self, instruction: Select):

        # 1. Check table existence
        if not self.symbol_table.table_exists(instruction.table_name):
            self.report_error(
                f"Table '{instruction.table_name}' is not declared."
            )
            return

        # 2. Check selected columns
        if instruction.columns != "*":

            for column_name in instruction.columns:

                if not self.symbol_table.column_exists(
                    instruction.table_name, column_name
                ):
                    self.report_error(
                        f"Column '{column_name}' does not exist."
                    )

        # 3. Check WHERE condition
        if instruction.condition is not None:

            condition = instruction.condition

            # Check whether the condition attribute exists
            if not self.symbol_table.column_exists(
                instruction.table_name, condition.attribute
            ):
                self.report_error(
                    f"Column '{condition.attribute}' does not exist."
                )
                return

            # Retrieve the attribute definition
            column = self.symbol_table.get_column(
                instruction.table_name, condition.attribute
            )

            # Check type compatibility
            if condition.value.data_type != column["type"]:
                self.report_error(
                    f"Incompatible condition value type. "
                    f"Expected {column['type']}, "
                    f"received {condition.value.data_type}."
                )

            allowed_operators = {
                "INTEGER": ["=", "!=", "<", ">", "<=", ">="],
                "REAL": ["=", "!=", "<", ">", "<=", ">="],
                "STRING": ["=", "!="]
            }

            if condition.operator not in allowed_operators[column["type"]]:
                self.report_error(
                    f"Operator '{condition.operator}' "
                    f"is not allowed for type {column['type']}."
                )
            