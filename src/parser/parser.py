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
    def __init__(self, tokens):
        self.tokens = tokens
        self.current_token_index = 0
        self.current_token = self.tokens[self.current_token_index]
        self.stack = stack.copy()
        self.curr_production = []
        self.matched = []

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
                    raise SyntaxError(f"Syntax error: expected {top}, got {self.current_token} at line {self.current_token.line}, column {self.current_token.column}")
            
            elif self.is_non_terminal(top):
                #if the top of the stack is a non-terminal, look up the parsing table for the production rule
                if(top , self.current_token.type.name) in PARSING_TABLE:
                    self.curr_production = PARSING_TABLE[(top , self.current_token.type.name)]
                    for symbol in reversed(self.curr_production):
                        if symbol != EPSILON:
                            self.stack.append(symbol)
                else: 
                    raise SyntaxError(f"Syntax error: expected {top}, got {self.current_token} at line {self.current_token.line}, column {self.current_token.column}")
            elif top == END_MARKER:
                if self.current_token_index == len(self.tokens):
                    print("Parsing completed successfully.")
                    return self.matched
                else:
                    raise SyntaxError(f"Syntax error: expected EOF, got {self.current_token} at line {self.current_token.line}, column {self.current_token.column}")
            else:
                raise ValueError(f"Unknown grammar symbol: {top}")
        
        return self.matched 
