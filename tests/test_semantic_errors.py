from src.AST.nodes import Program, CreateTable, Insert, Select, ColumnDefinition, Literal, Condition
from src.semantic.analyser import Analyzer
from src.diagnostics.errors import Diagnostic

# Create a valid table
create = CreateTable(
    table_name="Students",
    columns=[
        ColumnDefinition("id", "INTEGER"),
        ColumnDefinition("name", "STRING", 10),
        ColumnDefinition("average", "REAL")
    ]
)

# Insert with multiple errors
insert = Insert(
    table_name="Students",
    values=[
        Literal("Mouaadh", "STRING"),  # Expected INTEGER
        Literal("A very long student name", "STRING"),  # Exceeds size
        Literal(15.5, "REAL")
    ]
)

# Select with an invalid column
select = Select(
    table_name="Students",
    columns=["age"],
    condition=Condition(
        attribute="average",
        operator="=",
        value=Literal("excellent", "STRING")
    )
)

program = Program(
    name="University",
    instructions=[create, insert, select]
)

diagnostics = Diagnostic()
analyzer = Analyzer(program, diagnostics)

analyzer.analyze()
diagnostics.display()