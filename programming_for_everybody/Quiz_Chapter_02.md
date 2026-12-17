## Chapter 2 – Quiz Variables and Expressions

**1. Which of the following are valid ways to create a string in Python?** *(Select all that apply)*

- [ ] `Hello, World!`
- [x] `"Hello, World!"`
- [x] `'Hello, World!'`
- [ ] `\<Hello, World!>`

**Key note:** Double quotes and single quotes can both be used to define strings in Python.

**2. Which of the following is used to denote a block of code in Python?**

- [ ] Parentheses `()`
- [ ] Square brackets `[]`
- [ ] Curly braces `{}`
- [x] Indentation

**Key note:**
- Indentation is used to denote blocks of code in Python.
- Python conventionally uses 4 spaces for each indentation level.

```py
if age >= 18: # 4 spaces Inside the if block
    print("You are an adult")
    print("You can vote")

print("Finished") # 0 spaces Outside the if block
```

**3. Which function can be used to convert a string into an integer in Python?**

- [ ] `chr()`
- [ ] `str()`
- [ ] `float()`
- [x] `int()`

**Key note:** The `int()` function converts a string into an integer.

**4. Which of the following are valid variable names in Python?** *(Select all that apply)*

- [x] `_myVariable`
- [ ] `my-variable`
- [ ] `2ndVariable`
- [x] `myVariable`
- [x] `variable_name`

**Key notes:**
- CamelCase is acceptable.
- Underscores are commonly used in variable names.
- Variable names cannot start with a number or contain hyphens.

---

### Quiz – Module 2: Variables, Expressions and Statements

**1. Which of the following is a comment in Python?**

- [ ] `// This is a test`
- [ ] `/* This is a test */`
- [x] `# This is a test`
- [ ] `* This is a test`

**Key note:** Python comments are created using the `#` symbol. Everything following `#` on that line is considered a comment.

**2. In the following code, what is `x`?**

```python
x = 42
```

- [ ] A Central Processing Unit
- [x] A variable
- [ ] A function
- [ ] A constant

**Key note:** `x` is a variable assigned the value `42`.

**3. Which of the following is a bad Python variable name?**

- [x] `spam.23`
- [ ] `Spam`
- [ ] `spam_23`
- [ ] `spam23`

**Key note:** Variable names cannot contain a period (`.`).

**4. Which of the following is not a Python reserved word?**

- [x] `spam`
- [ ] `break`
- [ ] `continue`
- [ ] `for`

**Key note:** `spam` is not a Python reserved word.

**5. Assume the variable `x` has been initialized to an integer value (e.g., `x = 3`). What does the following statement do?**

```python
x = x + 2
```

- [ ] This would fail as it is a syntax error.
- [ ] Produce the value `false` because `x` can never equal `x + 2`.
- [ ] Create a function called `x` and put the value `2` in the function.
- [x] Retrieve the current value for `x`, add two to it and put the sum back into `x`.

**Key note:** The statement updates `x` by adding `2` to its current value.


**6. Which element of a mathematical expression in Python is evaluated first?**

- [ ] Addition `+`
- [x] Parentheses `()`
- [ ] Multiplication `*`
- [ ] Subtraction `-`

**Key note:** Parentheses have the highest priority in the order of operations.

**7. What is the value of the following expression?**

```python
42 % 10
```

- [ ] `0.42`
- [ ] `10`
- [ ] `4210`
- [x] `2`

**Key note:** The `%` operator returns the remainder of a division.

**8. What will be the value of `x` after the following statement executes?**

```python
x = 1 + 2 * 3 - 8 / 4
```

- [x] `5.0`
- [ ] `2.0`
- [ ] `8`
- [ ] `4`

**Key note:** Multiplication and division are evaluated before addition and subtraction. In Python 3, `/` returns a float.

**9. What will be the value of `x` when the following statement is executed?**

```python
x = int(98.6)
```

- [ ] `6`
- [ ] `99`
- [ ] `100`
- [x] `98`

**Key note:** `int()` removes the decimal part when converting a float to an integer.

**10. What does the Python `input()` function do?**

- [x] Pause the program and read data from the user.
- [ ] Connect to the network and retrieve a web page.
- [ ] Read the memory of the running program.
- [ ] Take a screenshot from an area of the screen.

**Key note:** `input()` pauses program execution and reads data entered by the user.

