from src.lexer.lexer import Lexer
from src.diagnostics.errors import Diagnostic

source = """
PROGRAMME University;

CREATE TABLE Students (
    id INTEGER,
    name STRING[50]@
);

INSERT INTO Students VALUES (1, 'Ahmed);

FIN
"""

diagnostics = Diagnostic()

lexer = Lexer(source, diagnostics)

tokens = lexer.tokenize()

print("TOKENS:")
for token in tokens:
    print(token)

diagnostics.display()