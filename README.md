# CSC110 Learning by Crafting Project

## Project Overview

This repository contains two learning materials designed for CSC110 students.

- **Homework Assignment:** Nested Loops — Classroom Seating Chart Generator
- **In-Class Activity:** Conditionals — Predict the Output

The homework helps students practice nested loops by generating a classroom seating chart. The in-class activity helps students understand conditional statements and logical operators by predicting and explaining program output.

## 1. Homework Assignment: Nested Loops

### Learning Outcomes

After completing the homework, students will be able to:

1. Explain how outer and inner loops work together.
2. Use nested `for` loops to generate structured output.
3. Use `range()` to control loop repetitions.
4. Use formatted strings to create seat labels.
5. Use `print()` and the `end` parameter to control output formatting.
6. Organize a program using functions, parameters, and return values.

### Files

- `homework_instructions.md` — Assignment description, tasks, examples, testing instructions, and submission checklist.
- `homework_starter.py` — Starter code for students.
- `homework_solution.py` — Reference solution for the instructor.

### How to Run the Homework

1. Download `homework_starter.py`.
2. Open the file in a Python editor or IDE.
3. Complete the TODO sections.
4. Save the completed file.
5. Run the program.
6. Test it with different numbers of rows and seats.

The solution file can be run separately to check the expected behavior:

```bash
python homework_solution.py
```

## 2. In-Class Activity: Conditionals

### Learning Goals

After completing the activity, students will be able to:

1. Identify which branch of an `if/elif/else` structure executes.
2. Explain why only the first true branch executes in an `if/elif/else` chain.
3. Evaluate Boolean expressions using `and`, `or`, and `not`.
4. Compare programs that use separate `if` statements with programs that use an `if/elif/else` structure.

### Targeted Misconceptions

**Misconception 1: Every true condition in an `if/elif/else` structure executes.**

The activity uses examples with multiple true conditions to show that Python executes only the first true branch.

**Misconception 2: Students confuse `and`, `or`, and `not`.**

The activity asks students to evaluate Boolean expressions and explain how each logical operator changes the result.

### Files

- `activity_prompts.md` — Student-facing activity instructions, code examples, and questions.
- `instructor_guide.md` — Learning goals, teaching sequence, instructor prompts, answer key, and evidence of learning.

### How to Use the Activity

1. Give students `activity_prompts.md`.
2. Ask students to predict the output before running each example.
3. Have students compare their predictions with a partner.
4. Run the code and discuss any differences.
5. Use `instructor_guide.md` to review expected answers and check student understanding.

## 3. Repository Structure

```text
CSC110-Learning-by-Crafting/
│
├── README.md
│
├── homework_instructions.md
├── homework_starter.py
├── homework_solution.py
│
├── activity_prompts.md
└── instructor_guide.md
```

## 4. Design Overview

The two materials focus on different CSC110 topics.

The homework focuses on nested loops and gives students an opportunity to write a complete Python program.

The in-class activity focuses on conditional statements. Students predict output, evaluate Boolean expressions, compare programs, and explain their reasoning with a partner.

The two materials are designed to support both programming practice and conceptual understanding.

## 5. Development and Commits

The repository should include at least two commits showing the development of the project.

Suggested commit sequence:

1. `Add initial project proposal and homework plan`
2. `Add homework instructions and starter code`
3. `Add homework solution`
4. `Add conditional activity prompts and instructor guide`
5. `Update README with project details`

Include a screenshot of the GitHub repository and its commit history in the project submission.

