# CSC110 Learning by Crafting Project

## Project Overview

This project contains two learning materials designed for students in CSC110. The purpose of this project is to help students understand and practice two different Python concepts through a homework assignment and an in-class activity.

The two selected topics are:

1. **Homework Assignment: Nested Loops **
2. **In-Class Activity: Conditional Statements **

The homework assignment gives students an opportunity to write a complete Python program using nested loops. The in-class activity allows students to practice tracing code, predicting program output, and explaining how conditional statements and logical operators work.

The two materials focus on different topics so that students can practice both writing code and understanding program behavior.

---

## 1. Homework Assignment: Nested Loops

### Topic

Nested Loops

### Assignment Overview

Students will create a Classroom Seating Chart Generator using Python.

The program asks the user to enter the number of rows in a classroom and the number of seats in each row. It then uses nested loops to generate and print a seating chart.

Each seat has a label indicating its row number and seat number. For example, `R1S1` represents the first seat in the first row.

### Learning Outcomes

After completing this assignment, students will be able to:

1. Explain how an outer loop and an inner loop work together in a nested loop.
2. Trace nested loops and predict their output.
3. Use nested `for` loops to generate structured output.
4. Use `range()` to control the number of loop repetitions.
5. Use formatted strings to create seat labels.
6. Use `print()` and the `end` parameter to control output formatting.
7. Organize a Python program using functions, parameters, and return values.

### Assignment Tasks

Students will complete three functions:

1. **`get_seating_info()`**
   - Ask the user for the number of rows and seats in each row.
   - Convert the inputs into integers.
   - Check that both numbers are positive.
   - Return the two values.

2. **`print_seating_chart(rows, seats_per_row)`**
   - Print the classroom seating chart heading.
   - Use an outer loop to go through each row.
   - Use an inner loop to go through each seat.
   - Print each seat label in the format `R#S#`.
   - Print each row on a separate line.

3. **`main()`**
   - Call `get_seating_info()` and store the returned values.
   - Call `print_seating_chart()` with those values.
   - Calculate and display the total number of seats.

### Homework Files

| File | Description |
|---|---|
| `Homework_instructions.md` | Assignment objective, learning outcomes, task descriptions, examples, testing instructions, and submission checklist. |
| `Homework_starter.py` | Starter code containing the required functions and TODO sections for students to complete. |
| `Homework_solution.py` | Example solution demonstrating one valid implementation of the assignment. |

### How to Run the Homework

Students should use the starter file to complete the assignment.

1. Download `Homework_starter.py`.
2. Open the file in a Python editor or IDE.
3. Read `Homework_instructions.md` before writing code.
4. Complete the TODO sections in the starter file.
5. Save the completed program.
6. Run the program and test it with different inputs.

To run the example solution, use:

```bash
python Homework_solution.py
```

The program uses standard Python features and does not require additional libraries.

### Example Output

For example, if the user enters 3 rows and 4 seats per row, the program should display:

```text
Classroom Seating Chart:
Row 1: R1S1 R1S2 R1S3 R1S4
Row 2: R2S1 R2S2 R2S3 R2S4
Row 3: R3S1 R3S2 R3S3 R3S4

Total number of seats: 12
```

---

## 2. In-Class Activity: Conditional Statements

### Topic

Conditional Statements: `if`, `elif`, `else`, `and`, `or`, and `not`

### Activity Overview

Students will participate in a "Predict the Output" activity.

Before running each code example, students will predict the output and identify which conditions will be evaluated. They will then run the code, compare their predictions with the actual results, and explain their reasoning.

The activity uses code examples, partner discussions, and program comparisons to help students understand conditional statements and logical operators.

### Learning Goals

After completing this activity, students will be able to:

1. Identify which branch of an `if/elif/else` structure executes.
2. Explain why Python executes only the first true branch in an `if/elif/else` structure.
3. Evaluate Boolean expressions using `and`, `or`, and `not`.
4. Explain how logical operators affect conditional expressions.
5. Compare programs that use separate `if` statements with programs that use an `if/elif/else` structure.

### Targeted Misconceptions

The activity focuses on two common misconceptions about conditional statements.

**Misconception 1: Every true condition in an `if/elif/else` structure will execute.**

Some students may think Python executes every block whose condition is true.

The activity addresses this by giving students a program in which more than one condition is true. Students predict the output and examine why Python executes only the first true branch.

**Misconception 2: Students confuse the meanings of `and`, `or`, and `not`.**

Some students may misunderstand how logical operators combine or reverse Boolean values.

The activity addresses this by asking students to evaluate different Boolean expressions, compare their results, and explain how changing an operator affects the condition.

### Activity Steps

The activity contains three main steps:

**Step 1: Understanding `if`, `elif`, and `else`**

Students examine a short program containing an `if`, multiple `elif` statements, and an `else` statement.

They predict the output and discuss what happens when more than one condition is true.

**Step 2: Understanding `and`, `or`, and `not`**

Students evaluate several Boolean expressions and predict whether each expression is `True` or `False`.

They compare the results and explain how each logical operator changes the condition.

**Step 3: Comparing Two Programs**

Students compare two short programs that use different conditional structures.

They predict the outputs, identify which conditions are true, and explain why the programs produce different results.

Students also create their own conditional example and exchange it with another pair for additional practice.

### Activity Files

| File | Description |
|---|---|
| `Activity_prompts.md` | Student-facing activity instructions, code examples, prediction questions, and reflection questions. |
| `Instructor_guide.md` | Instructor learning goals, materials, activity sequence, teaching prompts, answer key, and evidence of learning. |

### How to Use the Activity Materials

**For students:**

1. Open `Activity_prompts.md`.
2. Read each code example carefully.
3. Predict the output before running the code.
4. Record which conditions are true or false.
5. Compare predictions with a partner.
6. Run the code and discuss any differences.

**For instructors:**

1. Open `Instructor_guide.md` before the activity.
2. Prepare the student activity prompts and a Python environment.
3. Follow the activity sequence from introduction to wrap-up.
4. Use the provided questions to guide student discussions.
5. Refer to the answer key to review expected results.
6. Use the evidence of learning section to identify whether students understand the concepts or still have misconceptions.

---

## 4. How to Run and Access the Project

### Running the Python Program

The homework solution can be run using Thonny.

### Accessing the Activity

The student activity is available in:

```text
Activity_prompts.md
```

The instructor guide is available in:

```text
Instructor_guide.md
```

Both files can be opened directly in GitHub.

The code examples in the activity prompts can be copied into Thonny and run during the activity.
---
