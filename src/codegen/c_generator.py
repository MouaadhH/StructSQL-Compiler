from src.AST.nodes import CreateTable, Insert, Select
from src.diagnostics.errors import ErrorType, CompilerError, Diagnostic
import json

class CGenerator:

    def __init__(self, ast):
        self.ast = ast
    
        # Store table definitions
        self.tables = {}
    
        for instruction in ast.instructions:
            if isinstance(instruction, CreateTable):
                self.tables[instruction.table_name] = instruction.columns
    
        # Generate unique names for temporary C variables
        self.temp_counter = 0

    def generate(self):
        """Generate the complete C source code."""

        code = []

        # C source header
        code.append('#include <stdio.h>')
        code.append('#include "runtime.h"')
        code.append("")

        # Main function
        code.append("int main(void) {")

        # Generate each instruction
        for instruction in self.ast.instructions:
            generated_code = self.generate_instruction(instruction)

            if generated_code:
                code.append(generated_code)

        # End of main
        code.append("    return 0;")
        code.append("}")

        return "\n".join(code)

    def generate_instruction(self, instruction):

        if isinstance(instruction, CreateTable):
            return self.generate_create_table(instruction)

        elif isinstance(instruction, Insert):
            return self.generate_insert(instruction)

        elif isinstance(instruction, Select):
            return self.generate_select(instruction)

        else:
            raise ValueError(
                f"Unknown instruction: {type(instruction).__name__}"
            )

    def generate_create_table(self, instruction):
    
        table_name = instruction.table_name
        columns = instruction.columns
    
        # Use a C variable name for the table
        variable_name = f"table_{table_name}"
    
        code = []
    
        # Start the Table structure
        code.append(f"    struct Table {variable_name} = {{")
    
        code.append(f'        .name = "{table_name}",')
        code.append(f"        .column_count = {len(columns)},")
        code.append("        .record_count = 0,")
    
        code.append("        .columns = {")
    
        # Generate each column
        for column in columns:
        
            size = column.size if column.size is not None else 0
    
            code.append(
                f'            {{"{column.name}", "{column.data_type}", {size}}},'
            )
    
        code.append("        }")
        code.append("    };")
    
        # Call the runtime function
        code.append("")
        code.append(
            f"    if (!create_table(&{variable_name})) return 1;"
        )
    
        return "\n".join(code)

    def generate_insert(self, instruction):

        table_name = instruction.table_name
        variable_name = f"table_{table_name}"

        values = instruction.values

        code = []

        counter = self.temp_counter
        self.temp_counter += 1

        values_name = f"values_{counter}"

        # Generate the Value array
        code.append(f"    struct Value {values_name}[] = {{")

        for value in values:
            generated_value = self.generate_value(value)
            code.append(f"        {generated_value},")

        code.append("    };")

        # Call the runtime function
        code.append(
            f"    if (!insert_record(&{variable_name}, "
            f"{values_name}, {len(values)})) return 1;"
        )

        return "\n".join(code)

    

    def generate_value(self, value):

        if value.data_type == "INTEGER":
            return (
                f"{{.type = VALUE_INTEGER, "
                f".data.integer_value = {value.value}}}"
            )

        elif value.data_type == "REAL":
            return (
                f"{{.type = VALUE_REAL, "
                f".data.real_value = {value.value}}}"
            )

        elif value.data_type == "STRING":
            string_value = json.dumps(value.value)

            return (
                f"{{.type = VALUE_STRING, "
                f".data.string_value = {string_value}}}"
            )

        else:
            raise ValueError(f"Unknown value type: {value.data_type}")
        
    def generate_select(self, instruction):
    
        table_name = instruction.table_name
        variable_name = f"table_{table_name}"
    
        code = []
    
        counter = self.temp_counter
        self.temp_counter += 1
    
        # 1. Generate selected columns
        if instruction.columns == "*":
        
            selected_columns_name = "NULL"
            selected_count = -1
    
        else:
        
            columns = self.tables[table_name]
    
            selected_indexes = []
    
            for selected_column in instruction.columns:
            
                for index, column in enumerate(columns):
                
                    if column.name == selected_column:
                        selected_indexes.append(index)
                        break
                    
            selected_columns_name = f"selected_columns_{counter}"
    
            indexes = ", ".join(map(str, selected_indexes))
    
            code.append(
                f"    int {selected_columns_name}[] = {{{indexes}}};"
            )
    
            selected_count = len(selected_indexes)
    
        # 2. Generate WHERE condition
        if instruction.condition is None:
        
            condition_name = "NULL"
    
        else:
        
            condition = instruction.condition
    
            columns = self.tables[table_name]
    
            # Find the index of the condition column
            column_index = None
    
            for index, column in enumerate(columns):
            
                if column.name == condition.attribute:
                    column_index = index
                    break
                
            condition_name = f"condition_{counter}"
    
            generated_value = self.generate_value(condition.value)
    
            code.append("")
    
            code.append(f"    struct Condition {condition_name} = {{")
    
            code.append(f"        .column_index = {column_index},")
            code.append(f'        .operator = "{condition.operator}",')
            code.append(f"        .value = {generated_value}")
    
            code.append("    };")
    
        # 3. Call select_records()
        code.append("")
    
        code.append(
            f"    select_records(&{variable_name}, "
            f"{selected_columns_name}, "
            f"{selected_count}, "
            f"{'&' + condition_name if condition_name != 'NULL' else 'NULL'});"
        )
    
        return "\n".join(code)