# Instructor Guide: Predict the Output
---

## 1. Learning Goals

By the end of this activity, students will be able to:

1. Trace an `if/elif/else` statement and identify which branch executes.
2. Explain why only the first true branch in an `if/elif/else` structure executes.
3. Evaluate Boolean expressions using `and`, `or`, and `not`.
4. Predict program output and explain the reasoning behind it.

This activity focuses on conditionals, which is different from the homework topic of nested loops.

## 2. Targeted Misconceptions

This activity addresses two common misconceptions:

**Misconception 1:**
Students may believe that every condition that evaluates to `True` in an `if/elif/else` structure will execute.

**Correction:** Only the first condition that evaluates to `True` is executed. The remaining branches are skipped.

**Misconception 2:**
Students may confuse the meanings of `and`, `or`, and `not`.

**Correction:**
- `and`: Both conditions must be `True`.
- `or`: At least one condition must be `True`.
- `not`: Reverses a Boolean value.

## 3. Materials

The instructor should prepare:

- Student activity handout (`Activity_prompts.md`).
- A computer or projector to display Python code.
- Paper or a digital document for students to write their answers.


## 4. Activity Sequence

### Step 1: Understanding `if/elif/else`
**Instructor Actions:**
1. Display the first code example from the student handout.
2. Ask students to predict the output before running the code.
3. Ask students which condition is checked first.
4. Discuss why the remaining branches do not execute after a true condition is found.

**Teaching Focus:**

Pay attention to whether students understand that an `if/elif/else` structure selects only one branch.

### Step 2: Practicing `and`, `or`, and `not` 

**Instructor Actions:**
1. Ask students to evaluate the Boolean expressions in the handout.
2. Have students explain why each expression evaluates to `True` or `False`.
3. Review the differences between `and`, `or`, and `not`.

**Teaching Focus:**

Check whether students can distinguish between requiring both conditions to be true and requiring only one condition to be true.

### Step 3: Comparing Two Programs 
**Instructor Actions:**
1. Display the two programs in the handout.
2. Ask students to compare their structures.
3. Ask why the programs might produce different outputs.
4. Invite students to explain the difference between using separate `if` statements and using `if/elif`.

**Teaching Focus:**

Help students recognize that separate `if` statements are evaluated independently, while an `if/elif/else` structure executes only one branch.

### Step 4: Wrap-up and Review 

**Instructor Actions:**
1. Review the two targeted misconceptions.
2. Ask students to explain one important difference between separate `if` statements and `if/elif`.
3. Ask students to describe the meanings of `and`, `or`, and `not`.
4. Address any remaining questions.


## 5. Expected Answers and Teaching Notes

### Misconception 1: Multiple branches execute

Students should understand that an `if/elif/else` structure stops checking branches after the first true condition.


### Misconception 2: Confusing Boolean operators

Students should understand:

| Operator | Meaning | Example |
|---|---|---|
| `and` | Both conditions must be true | `True and False` → `False` |
| `or` | At least one condition must be true | `True or False` → `True` |
| `not` | Reverses the Boolean value | `not True` → `False` |


## 6. Evidence of Learning

The instructor can evaluate student understanding through their predictions and explanations.

| Learning Goal | Evidence of Understanding | Sign of Misunderstanding |
|---|---|---|
| Trace `if/elif/else` | Correctly identifies the first true branch | Believes multiple branches execute |
| Understand Boolean operators | Correctly evaluates `and`, `or`, and `not` | Confuses the logical meanings |
| Compare program structures | Explains why separate `if` statements can produce different results from `if/elif` | Assumes both structures behave identically |
| Explain program output | Gives a logical explanation for the predicted output | Gives an answer without understanding the execution process |

The activity is successful when students can both predict the correct output and explain why Python produces that result.

