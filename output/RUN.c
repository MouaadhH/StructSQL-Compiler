#include <stdio.h>
#include "runtime.h"

int main(void) {
    struct Table table_etudiants = {
        .name = "etudiants",
        .column_count = 3,
        .record_count = 0,
        .columns = {
            {"id", "INTEGER", 0},
            {"nom", "STRING", 20},
            {"moyenne", "REAL", 0},
        }
    };

    if (!create_table(&table_etudiants)) return 1;
    struct Table table_enseignant = {
        .name = "enseignant",
        .column_count = 3,
        .record_count = 0,
        .columns = {
            {"id", "INTEGER", 0},
            {"nom", "STRING", 20},
            {"moyenne", "REAL", 0},
        }
    };

    if (!create_table(&table_enseignant)) return 1;
    struct Value values_0[] = {
        {.type = VALUE_INTEGER, .data.integer_value = 1},
        {.type = VALUE_STRING, .data.string_value = "Amine"},
        {.type = VALUE_REAL, .data.real_value = 14.5},
    };
    if (!insert_record(&table_etudiants, values_0, 3)) return 1;
    struct Value values_1[] = {
        {.type = VALUE_INTEGER, .data.integer_value = 2},
        {.type = VALUE_STRING, .data.string_value = "Sara"},
        {.type = VALUE_REAL, .data.real_value = 9.25},
    };
    if (!insert_record(&table_etudiants, values_1, 3)) return 1;
    int selected_columns_2[] = {1, 2};

    struct Condition condition_2 = {
        .column_index = 2,
        .operator = ">=",
        .value = {.type = VALUE_REAL, .data.real_value = 10.0}
    };

    select_records(&table_etudiants, selected_columns_2, 2, &condition_2);
    return 0;
}