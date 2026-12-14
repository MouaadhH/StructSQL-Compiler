from src.diagnostics.errors import (
    ErrorType,
    CompilerError,
    Diagnostic
)
from .grammar import (
    PARSING_TABLE,
    TERMINALS,
    NON_TERMINALS,
    END_MARKER,
    EPSILON
)

stack = [END_MARKER, "Start"]

class Parser:
    """Syntax analyzer for the StructSQL language."""
    def __init__(self, tokens, diagnostics=None):
        self.tokens = tokens
        self.current_token_index = 0
        self.current_token = self.tokens[self.current_token_index]
        self.stack = stack.copy()
        self.curr_production = []
        self.matched = []
        self.diagnostics = diagnostics if diagnostics is not None else Diagnostic()


    def report_syntax_error(self, expected):
        self.diagnostics.add_error(
            CompilerError(
                ErrorType.SYNTAX,
                f"Expected {expected}, got {self.current_token.type.name}",
                self.current_token.line,
                self.current_token.column
            )
        )

    def recover(self):
        sync_tokens = {
            "SEMICOLON",
            "CREATE",
            "INSERT",
            "SELECT",
            "FIN",
            "EOF"
        }

        # Skip the remaining tokens of the malformed instruction
        while self.current_token.type.name not in sync_tokens:
            self.current_token_index += 1

            if self.current_token_index >= len(self.tokens):
                return False

            self.current_token = self.tokens[self.current_token_index]

        # Consume the semicolon if we find one
        if self.current_token.type.name == "SEMICOLON":
            self.current_token_index += 1

            if self.current_token_index >= len(self.tokens):
                return False

            self.current_token = self.tokens[self.current_token_index]

        # Stop if the program has ended
        if self.current_token.type.name in {"FIN", "EOF"}:
            return False

        return True    

    def is_terminal(self, symbol):
        return symbol in TERMINALS

    def is_non_terminal(self, symbol):
        return symbol in NON_TERMINALS
    
    def parse(self):
        while self.stack:
            # gets the top of the stack each time the loop iterates
            top = self.stack.pop() 
            
            if self.is_terminal(top):
                #if it matches the current token, pop it from the stack by advancing to the next token
                if top == self.current_token.type.name:
                    self.matched.append(self.current_token)
                    #advance to the next token
                    self.current_token_index += 1
                    if self.current_token_index < len(self.tokens):
                        self.current_token = self.tokens[self.current_token_index]
                else: 
                    self.report_syntax_error(top)
                    if not self.recover():
                        break
                    
                    self.stack = [END_MARKER, "Instructions"]
            
            elif self.is_non_terminal(top):
                #if the top of the stack is a non-terminal, look up the parsing table for the production rule
                if(top , self.current_token.type.name) in PARSING_TABLE:
                    self.curr_production = PARSING_TABLE[(top , self.current_token.type.name)]
                    for symbol in reversed(self.curr_production):
                        if symbol != EPSILON:
                            self.stack.append(symbol)
                else: 
                    self.report_syntax_error(top)
                    if not self.recover():
                        break
                    self.stack = [END_MARKER, "Instructions"]
                    
            elif top == END_MARKER:
                if self.current_token.type.name == "EOF":
                    if not self.diagnostics.has_errors():
                        print("Parsing completed successfully.")
                    return self.matched
                else:
                    self.report_syntax_error("EOF")
                    break            
            else:
                raise ValueError(f"Unknown grammar symbol: {top}")
        
        
