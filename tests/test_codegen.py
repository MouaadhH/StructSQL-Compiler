from src.compiler import Compiler
from src.codegen.c_generator import CGenerator


source = """
PROGRAMME University;

CREATE TABLE Students (
    id INTEGER,
    name STRING[50],
    average REAL
);

INSERT INTO Students VALUES (1, 'Mouaadh', 15.5);

INSERT INTO Students VALUES (2, 'Ahmed', 12.0);

SELECT * FROM Students;

SELECT name, average FROM Students;

SELECT * FROM Students WHERE average > 12.0;

FIN
"""


# 1. Compile StructSQL source into AST
compiler = Compiler(source)
ast = compiler.compile()


# 2. Generate C code from AST
generator = CGenerator(ast)
c_code = generator.generate()


# 3. Display generated C code
print("\n========== GENERATED C CODE ==========\n")
print(c_code)


# 4. Save generated C code into a file
with open("generated.c", "w", encoding="utf-8") as file:
    file.write(c_code)

print("\nC code successfully generated!")