from src.lexer.lexer import Lexer
from src.parser.parser import Parser
from src.AST.nodes import ASTBuilder
from src.semantic.analyser import Analyzer
from src.diagnostics.errors import Diagnostic


class Compiler:
    """Coordinates all phases of the StructSQL compiler."""

    def __init__(self, source_code):
        self.source_code = source_code
        self.diagnostics = Diagnostic()

    def compile(self):

        # 1. Lexical Analysis
        lexer = Lexer(self.source_code, self.diagnostics)
        tokens = lexer.tokenize()

        # 2. Syntax Analysis
        parser = Parser(tokens, self.diagnostics)
        matched_tokens = parser.parse()

        # Stop if lexical or syntax errors were found
        if self.diagnostics.has_errors():
            self.diagnostics.display()
            return None

        # 3. AST Construction
        ast_builder = ASTBuilder(matched_tokens)
        ast = ast_builder.build()

        # 4. Semantic Analysis
        analyzer = Analyzer(ast, self.diagnostics)
        analyzer.analyze()

        # Display all collected errors
        self.diagnostics.display()

        # Stop if semantic errors were found
        if self.diagnostics.has_errors():
            return None

        return ast