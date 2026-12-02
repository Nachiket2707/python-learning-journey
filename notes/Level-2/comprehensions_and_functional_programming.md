# Level 2 — Module 7: Comprehensions and Functional Programming

[Module index](README.md) · [Topic overview](../../PROGRESS.md)

## Explanation

Comprehensions build lists, dictionaries, or sets from iterables. A condition after the loop filters items; a conditional expression before the loop chooses a result for every item. Nested clauses follow the order of equivalent nested loops.

The student-performance example first filters active records, then maps those records to name/average pairs. A nested list comprehension flattens the active marks. `reduce` combines them using an initial value of zero. A dictionary comprehension selects passing averages, and a set comprehension finds unique marks.

The data flowing between stages matters: every stage that requires active students uses the filtered dataset. Empty mark lists receive a zero average in this educational example. Empty datasets produce empty collections and a zero total.

This is a complete reference version of the recorded student-performance exam exercise, with fictional data. In ordinary code, `sum(all_marks)` would be simpler than `reduce` for addition; reduce is included to demonstrate the module technique.

## Complete code

[Open the runnable example](../../exercises/level2/module07_functional.py). This code is a prepared educational reference, not a claim of original learner authorship.

From the repository root:

```bash
python3 exercises/level2/module07_functional.py
```

Expected output:

```text
Active students: ['Alex', 'Priya', 'Mira']
Averages: {'Alex': 80.0, 'Priya': 90.0, 'Mira': 40.0}
All marks: [80, 90, 70, 90, 95, 85, 30, 40, 50]
Total marks: 630
Passing students: {'Alex': 80.0, 'Priya': 90.0}
Unique marks: [30, 40, 50, 70, 80, 85, 90, 95]
```

## Module exam

[Exam exercise and code provenance](../../exams/Level-2/README.md#module-7). The complete code above can be run and inspected alongside the learning explanation.
