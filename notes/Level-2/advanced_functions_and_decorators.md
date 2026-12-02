# Level 2 — Module 4: Advanced Functions and Decorators

[Module index](README.md) · [Topic overview](../../PROGRESS.md)

## Explanation

Functions can be passed as values and returned by other functions. A closure retains access to an enclosing function's variables: `make_adder(10)` returns a function that remembers the offset.

A decorator wraps a function with additional behavior. `@multiply_result(2)` is a decorator factory: it remembers a factor and creates a wrapper that multiplies the original return value. `*arguments` and `**keywords` forward positional and named arguments. The wrapper returns the result rather than only printing it.

`functools.wraps` preserves metadata such as the wrapped function's name. Decoration happens when the function definition executes; the wrapped computation happens when it is called.

## Complete code

[Open the runnable example](../../exercises/level2/module04_decorators.py). This code is a prepared educational reference, not a claim of original learner authorship.

From the repository root:

```bash
python3 exercises/level2/module04_decorators.py
```

Expected output:

```text
Decorated result: 14
Preserved name: add
Closure result: 15
```

## Module exam

[Exam exercise and code provenance](../../exams/Level-2/README.md#module-4). The complete code above can be run and inspected alongside the learning explanation.
