from src.lexer.lexer import Lexer
from src.parser.parser import Parser
from src.diagnostics.errors import Diagnostic

source = """
PROGRAMM University

CREAT TABLE Students (
    id INTEGERR,
    name STRING[50],
    average REALL
)

INSERT INTO Students VALUES (1, 'Ahmed, 15.5);

SELEC * FROM Students;

INSERT INTO Teachers VALUES (2, 'Sara');

SELECT age, FROM UnknownTable WHERE age === 20;

FIN
"""

# Shared error collector
diagnostics = Diagnostic()

# Lexical analysis
lexer = Lexer(source, diagnostics)
tokens = lexer.tokenize()

# Syntax analysis
parser = Parser(tokens, diagnostics)
matched_tokens = parser.parse()

# Display all errors
diagnostics.display()