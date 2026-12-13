# Homework Assignment: Classroom Seating Chart Generator

## Objective

In this assignment, you will practice using nested loops in Python by creating a Classroom Seating Chart Generator.

Your program will ask the user to enter the number of rows in a classroom and the number of seats in each row. It will then generate a seating chart using nested loops.

Each seat will have a label showing its row number and seat number. For example, `R1S1` represents the first seat in the first row.

This assignment will help you understand how an outer loop and an inner loop work together to organize and repeat tasks.

## Learning Outcomes

After completing this assignment, you will be able to:

1. Explain the roles of outer and inner loops in a nested loop.
2. Use nested `for` loops to generate structured output.
3. Use `range()` to control the number of loop repetitions.
4. Use formatted strings to create labels using variable values.
5. Use the `print()` function and its `end` parameter to control output formatting.
6. Organize a Python program using functions, parameters, and return values.

## Before You Start

Before writing your code, think about how the program should work.

Consider the following questions:

- How will the program get the number of rows and seats from the user?
- How can the program make sure both numbers are positive?
- What should the outer loop control?
- What should the inner loop control?

You may write a short plan or pseudocode before beginning your implementation.

## Assignment Requirements

You must complete the three functions provided in `homework_starter.py`:

1. `get_seating_info()`
2. `print_seating_chart(rows, seats_per_row)`
3. `main()`

Do not change the function names or parameters. Do not modify the protected sections marked in the starter file.

### Task 1: Get Seating Information

Complete the function:

`get_seating_info()`

This function has no parameters and returns two integers.

Your function should:

1. Ask the user to enter the number of rows.
2. Convert the input into an integer.
3. Check that the number is positive.
4. If the number is zero or negative, display an error message and ask again.
5. Ask the user to enter the number of seats in each row.
6. Convert the input into an integer.
7. Check that the number is positive.
8. If the number is zero or negative, display an error message and ask again.
9. Return both values.

For this assignment, assume that the user enters a whole number. You only need to check whether the number is positive.

### Task 2: Generate the Seating Chart

Complete the function:

`print_seating_chart(rows, seats_per_row)`

This function receives two integer parameters and does not return a value.

Your function should:

1. Print the heading `Classroom Seating Chart:`.
2. Use an outer loop to go through each row.
3. Print a row label, such as `Row 1:`.
4. Inside the outer loop, use an inner loop to go through each seat in that row.
5. Print each seat using the format `R#S#`.
6. Keep all seats in the same row on one line.
7. Move to a new line after finishing each row.

For example, a row with three seats should look like this:

```text
Row 1: R1S1 R1S2 R1S3
```

Remember:

- The outer loop controls the rows.
- The inner loop controls the seats within each row.
- The inner loop should finish before the outer loop moves to the next row.

### Task 3: Complete the Main Function

Complete the function:

`main()`

Your function should:

1. Call `get_seating_info()` and store the two returned values.
2. Call `print_seating_chart()` using those values.
3. Calculate the total number of seats by multiplying the number of rows by the number of seats per row.
4. Print the total number of seats.

## Expected Output

### Example 1

If the user enters 3 rows and 4 seats per row, the output should look like this:

```text
Enter the number of rows: 3
Enter the number of seats in each row: 4

Classroom Seating Chart:
Row 1: R1S1 R1S2 R1S3 R1S4
Row 2: R2S1 R2S2 R2S3 R2S4
Row 3: R3S1 R3S2 R3S3 R3S4

Total number of seats: 12
```

### Example 2: Input Validation

If the user enters zero or a negative number, the program should ask again.

```text
Enter the number of rows: 0
Please enter a positive number.
Enter the number of rows: 2
Enter the number of seats in each row: -3
Please enter a positive number.
Enter the number of seats in each row: 2

Classroom Seating Chart:
Row 1: R1S1 R1S2
Row 2: R2S1 R2S2

Total number of seats: 4
```

Your output should follow the same general format. The number of rows and seats will depend on the user's input.

## Testing Your Program

Test your program using different inputs.

| Rows | Seats per Row | Expected Total Seats |
|---:|---:|---:|
| 1 | 1 | 1 |
| 2 | 3 | 6 |
| 3 | 4 | 12 |
| 4 | 2 | 8 |

Also test zero and negative inputs to make sure the program asks the user to enter a positive number again.


## Submission

Submit your completed `homework_starter.py` file.
