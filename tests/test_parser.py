import pytest
from src.lexer.lexer import Lexer
from src.parser.parser import Parser


VALID_PROGRAM = """
PROGRAMME University;
CREATE TABLE Students (id INTEGER, name STRING[50], grade REAL);
INSERT INTO Students VALUES (1, 'Ahmed', 15.5);
SELECT name, grade FROM Students WHERE grade >= 12.0;
FIN
"""


def test_valid_program_returns_matched_tokens():
    tokens = Lexer(VALID_PROGRAM).tokenize()
    matched = Parser(tokens).parse()

    # The AST builder needs the actual matched Token objects.
    assert isinstance(matched, list)
    assert [t.type.name for t in matched] == [t.type.name for t in tokens]


def test_invalid_program_raises_syntax_error():
    source = """
    PROGRAMME University;
    CREATE TABLE Students (id INTEGER);
    INSERT INTO Students VALUES (1;
    FIN
    """
    with pytest.raises(SyntaxError):
        Parser(Lexer(source).tokenize()).parse()


def test_empty_program_returns_matched_tokens():
    tokens = Lexer("PROGRAMME Empty; FIN").tokenize()
    matched = Parser(tokens).parse()

    assert isinstance(matched, list)
    assert [t.type.name for t in matched] == [
        "PROGRAMME", "IDENTIFIER", "SEMICOLON", "FIN", "EOF"
    ]
