# In-Class Activity: Predict the Output

## Activity Overview

In this activity, you will practice using Python conditionals by reading code, predicting program outputs, and explaining your reasoning.

You will work with:

- `if`, `elif`, and `else`
- Boolean operators: `and`, `or`, and `not`
- Differences between separate `if` statements and `if/elif` structures
---

## Step 1: Understanding `if/elif/else` 

Read the following code:

```python
score = 85

if score >= 70:
    print("You passed!")
elif score >= 80:
    print("Great job!")
else:
    print("Try again!")
```

### Questions

1. What will this program print?
2. Which condition is checked first?
3. Is the second condition also checked? Why or why not?
4. If `score` changes to `60`, what will the program print?

---

## Step 2: Practicing `and`, `or`, and `not`
Read each example and predict its output.

### Example A: Using `and`

```python
age = 19
has_ticket = False

if age >= 18 and has_ticket:
    print("You can enter.")
else:
    print("You cannot enter.")
```

**Questions:**

1. What will the program print?
2. Does the condition require one or both expressions to be true?
3. What would happen if `has_ticket` changed to `True`?

### Example B: Using `or`

```python
is_weekend = False
is_holiday = True

if is_weekend or is_holiday:
    print("No class today.")
else:
    print("Class is scheduled.")
```

**Questions:**

1. What will the program print?
2. Does `or` require both conditions to be true?
3. What would happen if both variables were `False`?

### Example C: Using `not`

```python
is_raining = False

if not is_raining:
    print("Let's go outside!")
else:
    print("Stay inside.")
```

**Questions:**

1. What will the program print?
2. What does `not` do to the value of `is_raining`?
3. What would happen if `is_raining` changed to `True`?

### Think and Discuss

Explain the difference between `and`, `or`, and `not` in your own words. Give one example of when each operator would be useful.

---

## Step 3: Comparing Two Programs 

Read both programs carefully.

### Program A: Separate `if` Statements

```python
temperature = 25

if temperature > 20:
    print("It is warm.")

if temperature > 15:
    print("It is above 15 degrees.")

if temperature > 30:
    print("It is very hot.")
```

### Program B: Using `if/elif/else`

```python
temperature = 25

if temperature > 20:
    print("It is warm.")
elif temperature > 15:
    print("It is above 15 degrees.")
else:
    print("It is cold.")
```

### Questions

1. Predict the output of Program A.
2. Predict the output of Program B.
3. Which program prints more than one message?
4. Why do the two programs produce different outputs?

### Think and Discuss

Both programs use similar conditions, but their structures are different.

Explain how Python handles separate `if` statements differently from an `if/elif/else` structure.

---

### Final Reflection

Write 2–3 sentences explaining one thing you learned from this activity and one mistake you understand better now.

---
