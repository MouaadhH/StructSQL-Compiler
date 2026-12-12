#include "runtime.h"

#include <string.h>
#include <stdio.h>
#include <stdlib.h>


int create_table(struct Table *table) {

    char filename[150];

    // Construct the filename
    snprintf(filename, sizeof(filename), "%s.dat", table->name);

    // Create the file
    FILE *file = fopen(filename, "w");

    // Check if the file was created
    if (file == NULL) {
        printf("Error: Could not create table %s\n", table->name);
        return 0;
    }

    fclose(file);

    printf("Table %s created successfully!\n", table->name);

    return 1;
}

int insert_record(struct Table *table, struct Value values[], int value_count) {

    char filename[150];

    // Construct filename
    snprintf(filename, sizeof(filename), "%s.dat", table->name);

    // Open file in append mode
    FILE *file = fopen(filename, "a");

    if (file == NULL) {
        printf("Error: Could not open %s\n", filename);
        return 0;
    }

    // Write values into the file
    for (int i = 0; i < value_count; i++) {

        if (i > 0) {
            fprintf(file, "|");
        }

        switch (values[i].type) {

            case VALUE_INTEGER:
                fprintf(file, "%d", values[i].data.integer_value);
                break;

            case VALUE_REAL:
                fprintf(file, "%g", values[i].data.real_value);
                break;

            case VALUE_STRING:
                fprintf(file, "%s", values[i].data.string_value);
                break;
        }
    }

    // Finish the record
    fprintf(file, "\n");

    fclose(file);

    table->record_count++;

    return 1;
}

int evaluate_condition(
    char *record_value,
    struct Column *column,
    struct Condition *condition
) {

    
    // CASE 1: INTEGER or REAL comparison
    if (strcmp(column->type, "INTEGER") == 0 ||
        strcmp(column->type, "REAL") == 0) {

        double left = atof(record_value);
        double right;

        if (condition->value.type == VALUE_INTEGER) {
            right = condition->value.data.integer_value;
        }
        else {
            right = condition->value.data.real_value;
        }

        if (strcmp(condition->operator, "=") == 0)
            return left == right;

        if (strcmp(condition->operator, "!=") == 0)
            return left != right;

        if (strcmp(condition->operator, "<") == 0)
            return left < right;

        if (strcmp(condition->operator, ">") == 0)
            return left > right;

        if (strcmp(condition->operator, "<=") == 0)
            return left <= right;

        if (strcmp(condition->operator, ">=") == 0)
            return left >= right;
    }

    // CASE 2: STRING comparison
    else if (strcmp(column->type, "STRING") == 0) {

        int result = strcmp(
            record_value,
            condition->value.data.string_value
        );

        if (strcmp(condition->operator, "=") == 0)
            return result == 0;

        if (strcmp(condition->operator, "!=") == 0)
            return result != 0;
    }

    return 0;
}

void select_records(struct Table *table, int selected_columns[], int selected_count,struct Condition *condition) {

    char filename[150];
    char line[2048];

    // Construct filename
    snprintf(filename, sizeof(filename), "%s.dat", table->name);

    // Open file in read mode
    FILE *file = fopen(filename, "r");

    if (file == NULL) {
        printf("Error: Could not open %s\n", filename);
        return;
    }

    // Display column headers
    int columns_to_display = (selected_count == -1)
                            ? table->column_count
                            : selected_count;
    
    // Display column headers
    for (int i = 0; i < columns_to_display; i++) {
    
        int column_index = (selected_count == -1) ? i: selected_columns[i];
    
        if (i > 0) {
            printf(" | ");
        }
    
        printf("%s", table->columns[column_index].name);
    }

    printf("\n");

    // Display separator
    printf("----------------------------------------\n");

    // Read records one by one
    while (fgets(line, sizeof(line), file) != NULL) {

        char *values[50];
        int count = 0;

        // Remove newline
        line[strcspn(line, "\n")] = '\0'; //prevent concatinatinating the next line to the current when the beffer still has space

        // Separate values
        char *token = strtok(line, "|");

        while (token != NULL && count < 50) {

            values[count] = token;
            count++;

            token = strtok(NULL, "|"); //Continue splitting the same string from where you stopped previously
        }

        // Check WHERE condition
        if (condition != NULL) {
        
            int condition_column = condition->column_index;
           // condition is satisfied means the if bloc is skipped,will go to the display section otherwise the continue will skip all the iteration to the next one
            if (!evaluate_condition(values[condition_column], &table->columns[condition_column], condition)) {
                continue;
            }
        }


        for (int i = 0; i < columns_to_display; i++) {

            int column_index = (selected_count == -1)
                            ? i
                            : selected_columns[i];

            if (i > 0) {
                printf(" | ");
            }

            printf("%s", values[column_index]);
        }

        printf("\n");
    }

    fclose(file);
}