## Chapter 4 – Quiz Functions

**1. Which Python keyword indicates the start of a function definition?**

- [x] `def`
- [ ] `return`
- [ ] `continue`
- [ ] `rad`

**Key note:** The `def` keyword is used to define a function in Python.

**2. How do you indicate the end of a function's code block?**

- [ ] Add a line with at least 10 dashes.
- [ ] Put `:` in the first column.
- [ ] Use the `END` keyword.
- [x] De-indent a line to the same level as the `def` keyword.

**Key note:** De-indentation to the same level as `def` indicates the end of a function block.

**3. In Python, what is `input()` best described as?**

- [x] A built-in function
- [ ] A user-defined function
- [ ] A data structure
- [ ] A reserved word

**Key note:** `input()` is a built-in function used to read input from the user.

**4. What does the following code print?**

```python
def thing():
    print('Hello')

print('There')
```

- [x] `There`
- [ ] `def`
   - `Hello`
- [ ] `thing`
   - `Hello`
   - `There`
- [ ] `thing`

**Key note:** Defining a function does not execute its code. Since `thing()` is never called, only `There` is printed.

**5. Which of the following is an argument to a function?**

```python
x = 'banana'
y = max(x)
z = y * 2
```

- [ ] `x`
- [ ] `max`
- [x] `x` (the value `'banana'` is passed)
- [ ] `y`

**Key note:** The variable ``x`` is passed as an argument to the function ``max()``. An argument is the value passed to a function when it is called.

**6. What will the following code print?**

```python
def func(x):
    print(x)

func(10)
func(20)
```

- [ ] `def`
- [ ] `x`
- [x] `10` followed by `20`
- [ ] `20` followed by `10`

**Key note:** A function can be called multiple times with different arguments.

**7. Which line will never execute?**

```python
def stuff():
    print('Hello')
    return
    print('World')

stuff()
```

- [ ] `def stuff():`
- [ ] `return`
- [x] `print('World')`
- [ ] `print('Hello')`

**Key note:** `return` ends the function immediately. Statements after it are not executed.

**8. What will the following program print?**

```python
def greet(lang):
    if lang == 'es':
        return 'Hola'
    elif lang == 'fr':
        return 'Bonjour'
    else:
        return 'Hello'

print(greet('fr'), 'Michael')
```

- [x] `Bonjour Michael`
- [ ] `Hola Michael`
- [ ] `Hello Michael`
- [ ] `def`

**Key note:** The ``greet`` function returns ``'Bonjour'`` for ``'fr'``, and 'Michael' is printed next to it.

**9. What does the following code print?**

```python
def addtwo(a, b):
    added = a + b
    return a

x = addtwo(2, 7)
print(x)
```

- [ ] `addtwo`
- [ ] `7`
- [ ] `14`
- [x] `2`

**Key note:** The function returns `added`. but it mistakenly returns `a`.

**10. What is the most important benefit of writing your own functions?**

- [x] Avoiding writing the same non-trivial code more than once.
- [ ] Every program longer than 10 lines must use a function.
- [ ] Avoiding more than 10 lines of sequential code.
- [ ] No function can have more than 10 statements.

**Key note:** Functions allow code to be reused and help manage program complexity.
- Deciding to write a function for your own use is something that you see when your programs reach a certain level of complexity.
- There are no strict rules about the length or number of statements, but functions help manage complexity by encapsulating repetitive code.