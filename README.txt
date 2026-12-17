1.Lexical analysis
 - tokens.py: Defines token types and the Token data structure.
 - lexer.py: Reads source characters and produces tokens.

2.Syntax analysis
 - grammar.py: Contains grammar definitions, FIRST/FOLLOW and parsing-table information, as appropriate to our parser design.
 - parser.py: Consumes tokens, checks syntax and constructs the AST.

3.AST
 - nodes.py: Defines the classes representing program structures.

4.Semantic analysis
 - symbol_table.py: Stores declarations and their properties.
 - analyzer.py: Checks declarations, types, references and semantic rules.

5.Code generation
 - c_generator.py: Converts validated AST nodes into C source code.
 - runtime.c: Implements reusable runtime functionality.

6.Diagnostics
 - errors.py: Defines diagnostic structures, error categories and formatting.

7.Application
 - compiler.py: Coordinates all compiler phases.
 - studio.py: gathering the graphical interface logic here 
 -studio.html: the gui fixed at the loclahost..

8.Testing
 - test_lexer.py: Lexer tests.
 - test_parser.py: Grammar and AST tests.
 - test_semantic.py: Semantic validation tests.
 - test_codegen.py: Generated C tests.
 - test_compiler.py: End-to-end tests.
