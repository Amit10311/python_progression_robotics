## Chapter 3 – Quiz Conditional Execution

**1. What do we do to a Python statement that is immediately after an `if` statement to indicate that the statement is to be executed only when the `if` statement is true?**

- [ ] Start the statement with a `#` character.
- [x] Indent the line below the `if` statement.
- [ ] Begin the statement with a curly brace `{`.
- [ ] Underline all of the conditional code.

**Key note:** Indentation indicates that a statement belongs to an `if` block.

**2. Which of these is not a comparison / logical operator?**

- [ ] `==`
- [ ] `<=`
- [ ] `>=`
- [ ] `!=`
- [x] `=`

**Key note:** `=` is an assignment operator, not a comparison operator.

**3. What is true about the following code segment?**

```python
if x == 5:
    print('Is 5')
    print('Is Still 5')
    print('Third 5')
```

- [x] Depending on the value of `x`, either all three print statements will execute or none of the statements will execute.
- [ ] The string `'Is 5'` will always print regardless of the value for `x`.
- [ ] The string `'Is 5'` will never print regardless of the value for `x`.
- [ ] Only two of the three print statements will print out if the value of `x` is less than zero.

**Key note:** All three statements have the same indentation, so they belong to the same `if` block.

**4. When you have multiple lines in an `if` block, how do you indicate the end of the `if` block?**

- [ ] Omit the semicolon `;` on the last line of the `if` block.
- [ ] Use a curly brace `{` after the last line of the `if` block.
- [x] De-indent the next line to the same level of indentation as the original `if` statement.
- [ ] Put the colon `:` character on a line by itself.

**Key note:** De-indentation indicates the end of a block in Python.

**5. You look at the following code. It looks perfect, but Python gives you an `IndentationError` on the second print statement. What is the most likely reason?**

```python
if x == 6:
    print('Is 6')
    print('Is Still 6')
    print('Third 6')
```

- [ ] Python thinks `'Still'` is a misspelled word in the string.
- [x] You have mixed tabs and spaces in the file.
- [ ] Python randomly emits indentation errors.
- [ ] Python has reached its limit on the largest Python program that can be run.

**Key note:** Mixing tabs and spaces can cause indentation errors, even when the code looks correctly aligned.

**6. What is the Python reserved word used in two-way `if` tests to indicate the block of code that is executed if the logical test is false?**

- [ ] `otherwise`
- [ ] `toggle`
- [x] `else`
- [ ] `iterate`

**Key note:** `else` executes when the `if` condition is `False`.

**7. What will the following code print out?**

```python
x = 0

if x < 2:
    print('Small')
elif x < 10:
    print('Medium')
else:
    print('LARGE')

print('All done')
```

- [x] `Small` and `All done`
- [ ] `Medium` and `All done`
- [ ] `Small`, `Medium`, `LARGE` and `All done`
- [ ] `Small`

**Key note:** Since `x < 2` is true, Python prints `Small` and skips the remaining conditional branches. `All done` executes outside the conditional structure.

**8. For the following code, what value of `x` will cause `Something else` to print out?**

```python
if x < 2:
    print('Below 2')
elif x >= 2:
    print('Two or more')
else:
    print('Something else')
```

- [ ] `x = -22`
- [ ] `x = -2.0`
- [x] This code will never print `Something else` regardless of the value for `x`.
- [ ] `x = 2.0`

**Key note:** The first two conditions cover all possible numeric values of `x`, making the `else` block unreachable.

**9. In the following code, what will be the last line to execute successfully?**

```python
(1) astr = 'Hello Bob'
(2) istr = int(astr)
(3) print('First', istr)
(4) astr = '123'
(5) istr = int(astr)
(6) print('Second', istr)
```

- [ ] `3`
- [ ] `6`
- [x] `1`
- [ ] `2`

**Key note:** The first line assigns a string to ``astr`` successfully.
- Line 2 causes a `ValueError` because `'Hello Bob'` cannot be converted into an integer. Execution stops at line 2.

**10.** For the following code,

```python
astr = 'Hello Bob'
istr = 0
try:
    istr = int(astr)
except:
    istr = -1
```
what will the value be for **`istr` after this code executes?**

- [x] `-1`
- [ ] `false`
- [ ] `NaN`
- [ ] A random number depending on the operating system.

**Key note:** The `except` block assigns -1 to istr because converting `'Hello Bob'` to an integer fails.