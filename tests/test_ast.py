from src.lexer.lexer import Lexer
from src.parser.parser import Parser
from src.AST.nodes import ASTBuilder, Program, CreateTable, Insert, Select, Literal, Condition


VALID_PROGRAM = """
PROGRAMME University;
CREATE TABLE Students (id INTEGER, name STRING[50], grade REAL);
INSERT INTO Students VALUES (1, 'Ahmed', 15.5);
SELECT name, grade FROM Students WHERE grade >= 12.0;
FIN
"""


def compile_to_ast(source):
    tokens = Lexer(source).tokenize()
    matched_tokens = Parser(tokens).parse()
    return ASTBuilder(matched_tokens).build()


def test_ast_has_three_instructions():
    ast = compile_to_ast(VALID_PROGRAM)
    assert isinstance(ast, Program)
    assert ast.name == "University"
    assert len(ast.instructions) == 3
    assert isinstance(ast.instructions[0], CreateTable)
    assert isinstance(ast.instructions[1], Insert)
    assert isinstance(ast.instructions[2], Select)


def test_create_table_node():
    create = compile_to_ast(VALID_PROGRAM).instructions[0]
    assert create.table_name == "Students"
    assert len(create.columns) == 3
    assert (create.columns[0].name, create.columns[0].data_type) == ("id", "INTEGER")
    assert (create.columns[1].name, create.columns[1].data_type, create.columns[1].size) == ("name", "STRING", 50)
    assert create.columns[2].data_type == "REAL"


def test_insert_node_and_literal_types():
    insert = compile_to_ast(VALID_PROGRAM).instructions[1]
    assert isinstance(insert, Insert)
    assert insert.table_name == "Students"
    assert [v.value for v in insert.values] == [1, "Ahmed", 15.5]
    assert [v.data_type for v in insert.values] == ["INTEGER", "STRING", "REAL"]


def test_select_node_and_condition():
    select = compile_to_ast(VALID_PROGRAM).instructions[2]
    assert isinstance(select, Select)
    assert select.table_name == "Students"
    assert select.columns == ["name", "grade"]
    assert isinstance(select.condition, Condition)
    assert select.condition.attribute == "grade"
    assert select.condition.operator == ">="
    assert select.condition.value == Literal(12.0, "REAL")


def test_select_all_without_condition():
    source = """
    PROGRAMME University;
    CREATE TABLE Students (id INTEGER);
    SELECT * FROM Students;
    FIN
    """
    select = compile_to_ast(source).instructions[1]
    assert select.columns == "*"
    assert select.condition is None
