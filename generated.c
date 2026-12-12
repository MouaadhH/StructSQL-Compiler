#include <stdio.h>
#include "runtime.h"

int main(void) {
    struct Table table_Students = {
        .name = "Students",
        .column_count = 3,
        .record_count = 0,
        .columns = {
            {"id", "INTEGER", 0},
            {"name", "STRING", 50},
            {"average", "REAL", 0},
        }
    };

    if (!create_table(&table_Students)) return 1;
    struct Value values_0[] = {
        {.type = VALUE_INTEGER, .data.integer_value = 1},
        {.type = VALUE_STRING, .data.string_value = "Mouaadh"},
        {.type = VALUE_REAL, .data.real_value = 15.5},
    };
    if (!insert_record(&table_Students, values_0, 3)) return 1;
    struct Value values_1[] = {
        {.type = VALUE_INTEGER, .data.integer_value = 2},
        {.type = VALUE_STRING, .data.string_value = "Ahmed"},
        {.type = VALUE_REAL, .data.real_value = 12.0},
    };
    if (!insert_record(&table_Students, values_1, 3)) return 1;

    select_records(&table_Students, NULL, -1, NULL);
    int selected_columns_3[] = {1, 2};

    select_records(&table_Students, selected_columns_3, 2, NULL);

    struct Condition condition_4 = {
        .column_index = 2,
        .operator = ">",
        .value = {.type = VALUE_REAL, .data.real_value = 12.0}
    };

    select_records(&table_Students, NULL, -1, &condition_4);
    return 0;
}