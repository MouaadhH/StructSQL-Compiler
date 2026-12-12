from src.AST.nodes import Program, CreateTable, Insert, Select, Literal
from .symbol_table import SymbolTable

class Analyzer:
    """Semantic Analyser"""
    def __init__(self, program: Program):
        self.program = program
        self.symbol_table = SymbolTable()

    def analyze(self):

        for instruction in self.program.instructions:

            if isinstance(instruction, CreateTable):
                self.CreateCheck(instruction)

            elif isinstance(instruction, Insert):
                self.InsertCheck(instruction)

            elif isinstance(instruction, Select):
                self.SelectCheck(instruction)

        return True        

    def CreateCheck(self, instruction: CreateTable):
        # Check if the table exist already 
        if(self.symbol_table.table_exists(instruction.table_name)):
            raise ValueError("Semantic ERROR a table is already declared ")
        #check column duplicate
        column_names = [column.name for column in instruction.columns]
        if len(column_names) != len(set(column_names)):
            raise ValueError("Semantic Error: Duplicate column declaration.")
        # we add the table the symbol table 
        self.symbol_table.add_table(instruction.table_name , instruction.columns)  


    def InsertCheck(self, instruction: Insert):
        # Check whether the table exists
        if not self.symbol_table.table_exists(instruction.table_name):
            raise ValueError(
                f"Semantic Error: Table '{instruction.table_name}' is not declared."
            )
        
        # Retrieve the table columns from the symbol tablee
        table = self.symbol_table.get_table(instruction.table_name)
        columns = list(table.values())

        # Check the number of values
        if len(instruction.values) > len(columns):
            raise ValueError("Semantic Error: Too many values in INSERT.")
    
        # 4. Check type compatibility
        for i, value in enumerate(instruction.values):
            column_type = columns[i]["type"]
            if value.data_type != column_type:
                raise ValueError(
                    f"Semantic Error: Type mismatch. "
                    f"Expected {column_type}, received {value.data_type}."
                )
    
            # 5. Check STRING size
            if column_type == "STRING":
                max_size = columns[i]["size"]
    
                if len(value.value) > max_size:
                    raise ValueError(
                        f"Semantic Error: String exceeds maximum size of {max_size}."
                    )


    def SelectCheck(self, instruction: Select):
    
        # 1. Check table existence
        if not self.symbol_table.table_exists(instruction.table_name):
            raise ValueError(
                f"Semantic Error: Table '{instruction.table_name}' is not declared."
            )
    
        # 2. Check selected columns
        if instruction.columns != "*":
        
            for column_name in instruction.columns:
            
                if not self.symbol_table.column_exists(
                    instruction.table_name, column_name
                ):
                    raise ValueError(
                        f"Semantic Error: Column '{column_name}' does not exist."
                    )
    
        # 3. Check WHERE condition
        if instruction.condition is not None:
        
            condition = instruction.condition
    
            # Check whether the condition attribute exists
            if not self.symbol_table.column_exists(
                instruction.table_name, condition.attribute
            ):
                raise ValueError(
                    f"Semantic Error: Column '{condition.attribute}' does not exist."
                )
    
            # Retrieve the attribute definition
            column = self.symbol_table.get_column(
                instruction.table_name, condition.attribute
            )
    
            # Check type compatibility
            if condition.value.data_type != column["type"]:
                raise ValueError(
                    f"Semantic Error: Incompatible condition value type. "
                    f"Expected {column['type']}, received {condition.value.data_type}."
                )
            allowed_operators = {
                "INTEGER": ["=", "!=", "<", ">", "<=", ">="],
                "REAL": ["=", "!=", "<", ">", "<=", ">="],
                "STRING": ["=", "!="]
            }
            if condition.operator not in allowed_operators[column["type"]]:
                raise ValueError(
                    f"Semantic Error: Operator '{condition.operator}' "
                    f"is not allowed for type {column['type']}."
                )
            