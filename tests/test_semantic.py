import pytest

from src.AST.nodes import (
    Program,
    CreateTable,
    Insert,
    Select,
    Literal,
    ColumnDefinition,
    Condition
)

from src.semantic.analyser import Analyzer


# ==========================================
# Helper: Create a valid Student table
# ==========================================

def create_student_table():
    return CreateTable(
        "Student",
        [
            ColumnDefinition("id", "INTEGER"),
            ColumnDefinition("name", "STRING", 50),
            ColumnDefinition("average", "REAL")
        ]
    )


# ==========================================
# 1. VALID PROGRAM
# ==========================================

def test_valid_program():

    program = Program(
        "Test",
        [
            create_student_table(),

            Insert(
                "Student",
                [
                    Literal(1, "INTEGER"),
                    Literal("Mouaadh", "STRING"),
                    Literal(15.5, "REAL")
                ]
            ),

            Select(
                "Student",
                ["name"],
                Condition("id", "=", Literal(1, "INTEGER"))
            )
        ]
    )

    analyzer = Analyzer(program)

    analyzer.analyze()


# ==========================================
# 2. DUPLICATE TABLE
# ==========================================

def test_duplicate_table():

    program = Program(
        "Test",
        [
            create_student_table(),
            create_student_table()
        ]
    )

    analyzer = Analyzer(program)

    with pytest.raises(ValueError):
        analyzer.analyze()


# ==========================================
# 3. DUPLICATE COLUMN
# ==========================================

def test_duplicate_column():

    table = CreateTable(
        "Student",
        [
            ColumnDefinition("id", "INTEGER"),
            ColumnDefinition("id", "REAL")
        ]
    )

    program = Program("Test", [table])

    analyzer = Analyzer(program)

    with pytest.raises(ValueError):
        analyzer.analyze()


# ==========================================
# 4. INSERT INTO UNDECLARED TABLE
# ==========================================

def test_insert_undeclared_table():

    program = Program(
        "Test",
        [
            Insert(
                "Student",
                [Literal(1, "INTEGER")]
            )
        ]
    )

    analyzer = Analyzer(program)

    with pytest.raises(ValueError):
        analyzer.analyze()


# ==========================================
# 5. INSERT TYPE MISMATCH
# ==========================================

def test_insert_type_mismatch():

    program = Program(
        "Test",
        [
            create_student_table(),

            Insert(
                "Student",
                [
                    Literal("hello", "STRING"),
                    Literal("Mouaadh", "STRING")
                ]
            )
        ]
    )

    analyzer = Analyzer(program)

    with pytest.raises(ValueError):
        analyzer.analyze()


# ==========================================
# 6. TOO MANY INSERT VALUES
# ==========================================

def test_insert_too_many_values():

    program = Program(
        "Test",
        [
            create_student_table(),

            Insert(
                "Student",
                [
                    Literal(1, "INTEGER"),
                    Literal("Mouaadh", "STRING"),
                    Literal(15.5, "REAL"),
                    Literal(100, "INTEGER")
                ]
            )
        ]
    )

    analyzer = Analyzer(program)

    with pytest.raises(ValueError):
        analyzer.analyze()


# ==========================================
# 7. STRING EXCEEDS MAXIMUM SIZE
# ==========================================

def test_string_exceeds_maximum_size():

    program = Program(
        "Test",
        [
            create_student_table(),

            Insert(
                "Student",
                [
                    Literal(1, "INTEGER"),
                    Literal("A" * 51, "STRING")
                ]
            )
        ]
    )

    analyzer = Analyzer(program)

    with pytest.raises(ValueError):
        analyzer.analyze()


# ==========================================
# 8. SELECT FROM UNDECLARED TABLE
# ==========================================

def test_select_undeclared_table():

    program = Program(
        "Test",
        [
            Select("Student", ["name"])
        ]
    )

    analyzer = Analyzer(program)

    with pytest.raises(ValueError):
        analyzer.analyze()


# ==========================================
# 9. SELECT UNDECLARED COLUMN
# ==========================================

def test_select_undeclared_column():

    program = Program(
        "Test",
        [
            create_student_table(),

            Select("Student", ["age"])
        ]
    )

    analyzer = Analyzer(program)

    with pytest.raises(ValueError):
        analyzer.analyze()


# ==========================================
# 10. WHERE TYPE MISMATCH
# ==========================================

def test_where_type_mismatch():

    program = Program(
        "Test",
        [
            create_student_table(),

            Select(
                "Student",
                ["name"],
                Condition("id", "=", Literal("hello", "STRING"))
            )
        ]
    )

    analyzer = Analyzer(program)

    with pytest.raises(ValueError):
        analyzer.analyze()


# ==========================================
# 11. INVALID WHERE OPERATOR
# ==========================================

def test_invalid_where_operator():

    program = Program(
        "Test",
        [
            create_student_table(),

            Select(
                "Student",
                ["name"],
                Condition("name", ">", Literal("Mouaadh", "STRING"))
            )
        ]
    )

    analyzer = Analyzer(program)

    with pytest.raises(ValueError):
        analyzer.analyze()