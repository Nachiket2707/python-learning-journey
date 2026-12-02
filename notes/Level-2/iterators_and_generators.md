# Level 2 — Module 5: Iterators and Generators

[Module index](README.md) · [Topic overview](../../PROGRESS.md)

## Explanation

An iterable supplies an iterator through `iter()`. An iterator provides successive values through `next()` and signals exhaustion with `StopIteration`.

The `CountUp` class implements `__iter__()` and `__next__()`. It is its own iterator and keeps its current position, so iterating again after exhaustion produces no more values. Create another instance to restart.

A generator function uses `yield` to produce a value and suspend execution. Calling `squares(4)` creates a generator; consuming it produces four squares on demand. Lazy iteration can avoid building an entire intermediate list. Converting to `list` here is only for a small, readable display.

## Complete code

[Open the runnable example](../../exercises/level2/module05_iteration.py). This code is a prepared educational reference, not a claim of original learner authorship.

From the repository root:

```bash
python3 exercises/level2/module05_iteration.py
```

Expected output:

```text
First: 1
Remaining: [2, 3]
Exhausted: []
Squares: [1, 4, 9, 16]
```

## Module exam

[Exam exercise and code provenance](../../exams/Level-2/README.md#module-5). The complete code above can be run and inspected alongside the learning explanation.
