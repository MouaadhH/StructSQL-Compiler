#ifndef RUNTIME_H
#define RUNTIME_H

struct Column {
    char name[100];
    char type[20];
    int size;
};

struct Table {
    char name[100];
    struct Column columns[50];
    int column_count;
    int record_count;
};

typedef enum {
    VALUE_INTEGER,
    VALUE_REAL,
    VALUE_STRING
} ValueType;

struct Value {
    ValueType type;

    union {
        int integer_value;
        double real_value;
        char string_value[256];
    } data;
};

struct Condition {
    int column_index;
    char operator[3];
    struct Value value;
};

/* Runtime function declarations */

int create_table(struct Table *table);

int insert_record(
    struct Table *table,
    struct Value values[],
    int value_count
);

void select_records(
    struct Table *table,
    int selected_columns[],
    int selected_count,
    struct Condition *condition
);

#endif