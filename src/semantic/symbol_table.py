
class SymbolTable:
    """The Symbol Table stores all the program tables"""
    def __init__(self):
        self.tables = {}

    def add_table(self, table_name, columns):
        self.tables[table_name] = {}
    
        for column in columns:
            self.tables[table_name][column.name] = {
                "type": column.data_type,
                "size": column.size
            }


    def table_exists(self, table_name):
        return table_name in self.tables
    
    
    def get_table(self, table_name):
        return self.tables.get(table_name)
    
    
    def column_exists(self, table_name, column_name):
        if not self.table_exists(table_name):
            return False
    
        return column_name in self.tables[table_name]
    
    
    def get_column(self, table_name, column_name):
        if not self.column_exists(table_name, column_name):
            return None
    
        return self.tables[table_name][column_name]