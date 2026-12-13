import pytest
from src.compiler import Compiler
from src.AST.nodes import Program


# 1. Valid program: CREATE + INSERT + SELECT
def test_valid_complete_program():
    source = """
    PROGRAMME University;

    CREATE TABLE Students (
        id INTEGER,
        name STRING[50],
        average REAL
    );

    INSERT INTO Students VALUES (1, 'Mouaadh', 15.5);

    SELECT * FROM Students;

    FIN
    """

    compiler = Compiler(source)
    ast = compiler.compile()

    assert isinstance(ast, Program)
    assert not compiler.diagnostics.has_errors()


# 2. Valid program: SELECT with WHERE
def test_valid_select_condition():
    source = """
    PROGRAMME University;

    CREATE TABLE Students (
        id INTEGER,
        average REAL
    );

    SELECT id FROM Students WHERE average >= 12.5;

    FIN
    """

    compiler = Compiler(source)
    ast = compiler.compile()

    assert isinstance(ast, Program)
    assert not compiler.diagnostics.has_errors()


# 3. Lexical error: unexpected character
def test_lexical_error():
    source = """
    PROGRAMME University;

    CREATE TABLE Students (
        id INTEGER,
        average REAL
    );

    @

    FIN
    """

    compiler = Compiler(source)
    ast = compiler.compile()

    assert ast is None
    assert compiler.diagnostics.has_errors()


# 4. Lexical error: unterminated string
def test_unterminated_string():
    source = """
    PROGRAMME University;

    CREATE TABLE Students (
        id INTEGER,
        name STRING[50]
    );

    INSERT INTO Students VALUES (1, 'Mouaadh);

    FIN
    """

    compiler = Compiler(source)
    ast = compiler.compile()

    assert ast is None
    assert compiler.diagnostics.has_errors()


# 5. Syntax error: missing semicolon
def test_missing_semicolon():
    source = """
    PROGRAMME University;

    CREATE TABLE Students (
        id INTEGER
    )

    FIN
    """

    compiler = Compiler(source)
    ast = compiler.compile()

    assert ast is None
    assert compiler.diagnostics.has_errors()


# 6. Semantic error: inserting into undeclared table
def test_insert_undeclared_table():
    source = """
    PROGRAMME University;

    INSERT INTO Teachers VALUES (1);

    FIN
    """

    compiler = Compiler(source)
    ast = compiler.compile()

    assert ast is None
    assert compiler.diagnostics.has_errors()


# 7. Semantic error: incompatible INSERT type
def test_insert_wrong_type():
    source = """
    PROGRAMME University;

    CREATE TABLE Students (
        id INTEGER
    );

    INSERT INTO Students VALUES ('Ahmed');

    FIN
    """

    compiler = Compiler(source)
    ast = compiler.compile()

    assert ast is None
    assert compiler.diagnostics.has_errors()


# 8. Semantic error: selecting nonexistent column
def test_select_unknown_column():
    source = """
    PROGRAMME University;

    CREATE TABLE Students (
        id INTEGER,
        name STRING[50]
    );

    SELECT age FROM Students;

    FIN
    """

    compiler = Compiler(source)
    ast = compiler.compile()

    assert ast is None
    assert compiler.diagnostics.has_errors()