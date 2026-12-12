
# 1. GRAMMAR SYMBOLS
EPSILON = "ε"
END_MARKER = "$"


# 2. GRAMMAR PRODUCTIONS
GRAMMAR = {

    "Start": [ 
        ["PROGRAMME", "IDENTIFIER", "SEMICOLON",
        "Instructions", "FIN", "EOF"]# 1
    ],

    "Instructions": [  
        ["CREATE", "TABLE", "IDENTIFIER", "LPAREN",
        "IDENTIFIER", "TYPE", "ParamCreate",
        "RPAREN", "SEMICOLON", "Instructions"],# 2

        ["INSERT", "INTO", "IDENTIFIER", "VALUES", 
        "LPAREN", "Value", "ParamInsert",
        "RPAREN", "SEMICOLON", "Instructions"],#3

        ["SELECT", "SelectTail"], #4

        [EPSILON] #5
    ],

    "SelectTail": [ 
        ["STAR", "FROM", "IDENTIFIER",
        "Condition", "SEMICOLON", "Instructions"],# 6

        ["IDENTIFIER", "ParamSelect", "FROM", 
        "IDENTIFIER", "Condition",
        "SEMICOLON", "Instructions"]# 7
    ],

    "ParamCreate": [ 
        ["COMMA", "IDENTIFIER", "TYPE", "ParamCreate"],#8
        [EPSILON] #9
    ],

    "ParamInsert": [ 
        ["COMMA", "Value", "ParamInsert"],# 10
        [EPSILON] #11
    ],

    "ParamSelect": [ 
        ["COMMA", "IDENTIFIER", "ParamSelect"],# 12
        [EPSILON] #13
    ],

    "Condition": [ 
        ["WHERE", "IDENTIFIER", "OPERATOR", "Value"],# 14
        [EPSILON] #15
    ],

    "Value": [ 
        ["INTEGER_LITERAL"], # 16
        ["REAL_LITERAL"], #17
        ["STRING_LITERAL"] #18
    ],

    "TYPE": [ 
        ["INTEGER"],# 19
        ["REAL"], #20
        ["STRING", "LBRACKET", 
        "INTEGER_LITERAL", "RBRACKET"] ##21
    ],

    "OPERATOR": [ 
        ["EQUAL"],# 22
        ["NOT_EQUAL"], # 23
        ["LESS"], # 24
        ["GREATER"], # 25
        ["LESS_EQUAL"], # 26
        ["GREATER_EQUAL"] # 27
    ]
}



# 3. TERMINALS AND NON-TERMINALS
NON_TERMINALS = list(GRAMMAR.keys())
TERMINALS = {
    "PROGRAMME", "IDENTIFIER", "SEMICOLON",
    "CREATE", "TABLE", "LPAREN", "RPAREN",
    "INSERT", "INTO", "VALUES", "SELECT",
    "STAR", "FROM", "WHERE", "COMMA",
    "INTEGER_LITERAL", "REAL_LITERAL",
    "STRING_LITERAL", "INTEGER", "REAL",
    "STRING", "LBRACKET", "RBRACKET",
    "EQUAL", "NOT_EQUAL", "LESS",
    "GREATER", "LESS_EQUAL",
    "GREATER_EQUAL" , "FIN", "EOF"
}

#4 . FIRST AND FOLLOW SETS
FIRST = {
    "Start": {"PROGRAMME"},
    "Instructions": {"CREATE", "INSERT", "SELECT", EPSILON},
    "SelectTail": {"STAR", "IDENTIFIER"},
    "ParamCreate": {"COMMA", EPSILON},
    "ParamInsert": {"COMMA", EPSILON},
    "ParamSelect": {"COMMA", EPSILON},
    "Condition": {"WHERE", EPSILON},
    "Value": {"INTEGER_LITERAL", "REAL_LITERAL", "STRING_LITERAL"},
    "TYPE": {"INTEGER", "REAL", "STRING"},
    "OPERATOR": {"EQUAL", "NOT_EQUAL", "LESS",
                "GREATER", "LESS_EQUAL",
                "GREATER_EQUAL"}
}

FOLLOW = {
    "Start": {END_MARKER},
    "Instructions": {"FIN"},
    "SelectTail": {"FIN"},
    "ParamCreate": {"RPAREN"},
    "ParamInsert": {"RPAREN"},
    "ParamSelect": {"FROM"},
    "Condition": {"SEMICOLON"},
    "Value": {"COMMA", "RPAREN", "SEMICOLON"},
    "TYPE": {"COMMA", "RPAREN"},
    "OPERATOR": {"INTEGER_LITERAL", "REAL_LITERAL", "STRING_LITERAL"}
}

# 5. PARSING TABLE
PARSING_TABLE = {

    # Start
    ("Start", "PROGRAMME"): [
        "PROGRAMME", "IDENTIFIER", "SEMICOLON",
        "Instructions", "FIN", "EOF"
    ],

    # Instructions
    ("Instructions", "CREATE"): [
        "CREATE", "TABLE", "IDENTIFIER", "LPAREN",
        "IDENTIFIER", "TYPE", "ParamCreate",
        "RPAREN", "SEMICOLON", "Instructions"
    ],

    ("Instructions", "INSERT"): [
        "INSERT", "INTO", "IDENTIFIER", "VALUES",
        "LPAREN", "Value", "ParamInsert",
        "RPAREN", "SEMICOLON", "Instructions"
    ],

    ("Instructions", "SELECT"): [
        "SELECT", "SelectTail"
    ],

    ("Instructions", "FIN"): [
        EPSILON
    ],

    # SelectTail
    ("SelectTail", "STAR"): [
        "STAR", "FROM", "IDENTIFIER",
        "Condition", "SEMICOLON", "Instructions"
    ],

    ("SelectTail", "IDENTIFIER"): [
        "IDENTIFIER", "ParamSelect", "FROM",
        "IDENTIFIER", "Condition",
        "SEMICOLON", "Instructions"
    ],

    # ParamCreate
    ("ParamCreate", "COMMA"): [
        "COMMA", "IDENTIFIER", "TYPE", "ParamCreate"
    ],

    ("ParamCreate", "RPAREN"): [
        EPSILON
    ],

    # ParamInsert
    ("ParamInsert", "COMMA"): [
        "COMMA", "Value", "ParamInsert"
    ],

    ("ParamInsert", "RPAREN"): [
        EPSILON
    ],

    # ParamSelect
    ("ParamSelect", "COMMA"): [
        "COMMA", "IDENTIFIER", "ParamSelect"
    ],

    ("ParamSelect", "FROM"): [
        EPSILON
    ],

    # Condition
    ("Condition", "WHERE"): [
        "WHERE", "IDENTIFIER", "OPERATOR", "Value"
    ],

    ("Condition", "SEMICOLON"): [
        EPSILON
    ],

    # Value
    ("Value", "INTEGER_LITERAL"): [
        "INTEGER_LITERAL"
    ],

    ("Value", "REAL_LITERAL"): [
        "REAL_LITERAL"
    ],

    ("Value", "STRING_LITERAL"): [
        "STRING_LITERAL"
    ],

    # TYPE
    ("TYPE", "INTEGER"): [
        "INTEGER"
    ],

    ("TYPE", "REAL"): [
        "REAL"
    ],

    ("TYPE", "STRING"): [
        "STRING", "LBRACKET",
        "INTEGER_LITERAL", "RBRACKET"
    ],

    # OPERATOR
    ("OPERATOR", "EQUAL"): [
        "EQUAL"
    ],

    ("OPERATOR", "NOT_EQUAL"): [
        "NOT_EQUAL"
    ],

    ("OPERATOR", "LESS"): [
        "LESS"
    ],

    ("OPERATOR", "GREATER"): [
        "GREATER"
    ],

    ("OPERATOR", "LESS_EQUAL"): [
        "LESS_EQUAL"
    ],

    ("OPERATOR", "GREATER_EQUAL"): [
        "GREATER_EQUAL"
    ]
}


print(NON_TERMINALS)
