from .tokens import TokenType ,Token
import re
Keyword = {
    "CREATE": TokenType.CREATE,
    "SELECT": TokenType.SELECT,
    "VALUES": TokenType.VALUES,
    "INTO": TokenType.INTO,
    "FROM": TokenType.FROM,
    "TABLE": TokenType.TABLE,
    "WHERE": TokenType.WHERE,
    "INSERT": TokenType.INSERT,
    "PROGRAMME": TokenType.PROGRAMME,
    "FIN": TokenType.FIN
}

def is_IDENT(word : str)-> bool:
    return re.fullmatch(r"^[a-zA-Z][a-zA-Z0-9]*$", word) is not None

DataTypes = {
    "INTEGER": TokenType.INTEGER,
    "REAL": TokenType.REAL,
    "STRING": TokenType.STRING   
}

SEPARATORS = {
    "(": TokenType.LPAREN,
    ")": TokenType.RPAREN,
    "[": TokenType.LBRACKET,
    "]": TokenType.RBRACKET,
    ",": TokenType.COMMA,
    ";": TokenType.SEMICOLON,
    "*": TokenType.STAR
}

Operators = {
    "=": TokenType.EQUAL,
    "!=": TokenType.NOT_EQUAL,
    "<": TokenType.LESS,
    ">": TokenType.GREATER,
    "<=": TokenType.LESS_EQUAL,
    ">=": TokenType.GREATER_EQUAL
}


class Lexer:

    def __init__(self, source):

        self.source = source
        self.position = 0
        self.line = 1
        self.column = 1

        self.current_char = (
            self.source[self.position]
            if self.source else None
        )
    #helper functions 
    def advance(self):
        """jumps to the next character"""
        if self.current_char == "\n":
            self.line += 1
            self.column = 1
        else:
            self.column += 1

        self.position += 1

        if self.position < len(self.source):
            self.current_char = self.source[self.position]
        else:
            self.current_char = None

    def peek(self):
        """checks the next character"""
        next_position = self.position + 1

        if next_position < len(self.source):
            return self.source[next_position]

        return None

    # read functions
    def read_identifier(self):
        """reads identifiers, keywords, datatypes"""
        start_column = self.column
        start_line = self.line
        result = ""
    
        while (
            self.current_char is not None and self.current_char.isascii() and self.current_char.isalnum()):
    
            result += self.current_char
    
            self.advance()
    
        word = result.upper()
    
        if word in Keyword :
    
            token_type = Keyword[word]
    
        elif word in DataTypes:
    
            token_type = DataTypes[word]
    
        else:
    
            token_type = TokenType.IDENTIFIER
    
        return Token(
            type=token_type,
            value=result,
            line=start_line,
            column=start_column
        )
    
    def skip_whitespace(self):
        """skips additional white spaces"""
        while self.current_char is not None and self.current_char.isspace():
            self.advance()

    def read_number(self):
        """identifiy real and integer literals"""
        start_line = self.line
        start_column = self.column
        result = ""
    
        while self.current_char is not None and self.current_char.isdigit():
            result += self.current_char
            self.advance()
    
        if self.current_char == ".":
            if self.peek() is None or not self.peek().isdigit():
                raise ValueError(
                    f"Invalid real number at line {start_line}, column {start_column}"
                )
    
            result += self.current_char
            self.advance()
    
            while self.current_char is not None and self.current_char.isdigit():
                result += self.current_char
                self.advance()
    
            token_type = TokenType.REAL_LITERAL
    
        else:
            token_type = TokenType.INTEGER_LITERAL
    
        return Token(
            type=token_type,
            value=result,
            line=start_line,
            column=start_column
        )

    def read_string(self):
        """handels strings"""
        start_line = self.line
        start_column = self.column
    
        self.advance()  # Skip opening quote
    
        result = ""
    
        while self.current_char is not None and self.current_char != "'":
            result += self.current_char
            self.advance()
    
        if self.current_char is None:
            raise ValueError(
                f"Unterminated string at line {start_line}, column {start_column}"
            )
    
        self.advance()  # Skip closing quote
    
        return Token(
            type=TokenType.STRING_LITERAL,
            value=result,
            line=start_line,
            column=start_column
        )

    def next_token(self):
        """recognize one token"""
        #1 Ignore whitespace
        self.skip_whitespace()
    
        #2 End of source
        if self.current_char is None:
            return Token(
                type=TokenType.EOF,
                value="",
                line=self.line,
                column=self.column
            )
    
        #3 Identifier, keyword or data type
        if self.current_char.isalpha():
            return self.read_identifier()
    
        #4 Integer or real number
        if self.current_char.isdigit():
            return self.read_number()
    
        #5 String literal
        if self.current_char == "'":
            return self.read_string()
    
        #6 Check two-character operators first
        if self.peek() is not None:
            operator = self.current_char + self.peek()
    
            if operator in Operators:
                start_line = self.line
                start_column = self.column
    
                self.advance()
                self.advance()
    
                return Token(
                    type=Operators[operator],
                    value=operator,
                    line=start_line,
                    column=start_column
                )
    
        # 7. Check one-character operators
        if self.current_char in Operators:
            start_line = self.line
            start_column = self.column
    
            operator = self.current_char
            self.advance()
    
            return Token(
                type=Operators[operator],
                value=operator,
                line=start_line,
                column=start_column
            )
    
        # 8. Check separators
        if self.current_char in SEPARATORS:
            start_line = self.line
            start_column = self.column
    
            separator = self.current_char
            self.advance()
    
            return Token(
                type=SEPARATORS[separator],
                value=separator,
                line=start_line,
                column=start_column
            )
    
        # 9. Unknown character
        raise ValueError(
            f"Unexpected character '{self.current_char}' "
            f"at line {self.line}, column {self.column}"
        )

    def tokenize(self):
        """recognize all tokens"""
        tokens = []
    
        while True:
            token = self.next_token()
    
            tokens.append(token)
    
            if token.type == TokenType.EOF:
                break
    
        return tokens