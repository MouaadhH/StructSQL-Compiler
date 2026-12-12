import pytest
from src.lexer.lexer import Lexer


def test_program_tokens():
    tokens = Lexer("PROGRAMME University; FIN").tokenize()
    assert [t.type.name for t in tokens] == [
        "PROGRAMME", "IDENTIFIER", "SEMICOLON", "FIN", "EOF"
    ]
    assert tokens[1].value == "University"


def test_create_table_tokens():
    source = "CREATE TABLE Students (id INTEGER, name STRING[50]);"
    tokens = Lexer(source).tokenize()
    assert [t.type.name for t in tokens] == [
        "CREATE", "TABLE", "IDENTIFIER", "LPAREN",
        "IDENTIFIER", "INTEGER", "COMMA", "IDENTIFIER",
        "STRING", "LBRACKET", "INTEGER_LITERAL", "RBRACKET",
        "RPAREN", "SEMICOLON", "EOF"
    ]


def test_numeric_literals():
    tokens = Lexer("123 15.5").tokenize()
    assert (tokens[0].type.name, tokens[0].value) == ("INTEGER_LITERAL", "123")
    assert (tokens[1].type.name, tokens[1].value) == ("REAL_LITERAL", "15.5")


def test_string_literal():
    token = Lexer("'Ahmed'").tokenize()[0]
    assert token.type.name == "STRING_LITERAL"
    assert token.value == "Ahmed"


def test_two_character_operators():
    tokens = Lexer(">= !=").tokenize()
    assert [t.type.name for t in tokens] == ["GREATER_EQUAL", "NOT_EQUAL", "EOF"]


def test_unterminated_string_raises_error():
    with pytest.raises(ValueError, match="Unterminated string"):
        Lexer("'Ahmed").tokenize()


def test_unknown_character_raises_error():
    with pytest.raises(ValueError, match="Unexpected character"):
        Lexer("@").tokenize()
