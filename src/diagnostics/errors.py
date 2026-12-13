from dataclasses import dataclass
from enum import Enum


# 1. Error categories
class ErrorType(Enum):
    LEXICAL = "Lexical Error"
    SYNTAX = "Syntax Error"
    SEMANTIC = "Semantic Error"


# 2. Structure representing one compiler error
@dataclass
class CompilerError:
    error_type: ErrorType
    message: str
    line: int = None
    column: int = None

    def __str__(self):

        location = ""

        if self.line is not None:
            location = f" at line {self.line}"

            if self.column is not None:
                location += f", column {self.column}"

        return f"{self.error_type.value}{location}: {self.message}"


# 3. Centralized error collector
class Diagnostic:

    def __init__(self):
        self.errors = []

    # Add a new error
    def add_error(self, error: CompilerError):
        self.errors.append(error)

    # Check whether errors exist
    def has_errors(self):
        return len(self.errors) > 0

    # Return the total number of errors
    def error_count(self):
        return len(self.errors)

    # Display all errors
    def display(self):

        if not self.has_errors():
            print("\nCompilation successful: no errors found.")
            return

        print(f"\nCompilation failed: {self.error_count()} error(s) found.\n")

        for index, error in enumerate(self.errors, start=1):
            print(f"{index}. {error}")