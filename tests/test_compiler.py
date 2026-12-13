from src.compiler import Compiler
from src.AST.nodes import Program


VALID_PROGRAM = """
PROGRAMME University;

CREATE TABLE Students (
    id INTEGER,
    name STRING[50],
    average REAL
);

INSERT INTO Students VALUES (1, 'Mouaadh', 15.5);

SELECT * FROM Students WHERE id = 1;

FIN
"""


def test_complete_compilation():
    compiler = Compiler(VALID_PROGRAM)

    ast = compiler.compile()

    assert isinstance(ast, Program)
    assert ast.name == "University"
    assert len(ast.instructions) == 3
    assert not compiler.diagnostics.has_errors()


def test_compilation_with_invalid_syntax():
    source = """
    PROGRAMME University;
    CREATE TABLE Students (id INTEGER)
    FIN
    """

    compiler = Compiler(source)

    ast = compiler.compile()

    assert ast is None
    assert compiler.diagnostics.has_errors()


def test_compilation_with_semantic_error():
    source = """
    PROGRAMME University;

    INSERT INTO Students VALUES (1);

    FIN
    """

    compiler = Compiler(source)

    ast = compiler.compile()

    assert ast is None
    assert compiler.diagnostics.has_errors()