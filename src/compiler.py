from src.lexer.lexer import Lexer
from src.parser.parser import Parser
from src.AST.nodes import ASTBuilder
from src.semantic.analyser import Analyzer


class Compiler:
    """Coordinates all phases of the StructSQL compiler."""

    def __init__(self, source_code):
        self.source_code = source_code

    def compile(self):

        # 1. Lexical Analysis
        lexer = Lexer(self.source_code)
        tokens = lexer.tokenize()

        # 2. Syntax Analysis
        parser = Parser(tokens)
        matched_tokens = parser.parse()

        # 3. AST Construction
        ast_builder = ASTBuilder(matched_tokens)
        ast = ast_builder.build()

        # 4. Semantic Analysis
        analyzer = Analyzer(ast)
        analyzer.analyze()

        return ast