# Level 2 — Module 2: Inheritance and Polymorphism

[Module index](README.md) · [Topic overview](../../PROGRESS.md)

## Explanation

Inheritance lets a specialized class reuse a base class. The example stores each employee's name in the base class; subclasses call `super().__init__(name)` before adding their own attributes.

Polymorphism means callers can use the same operation with different object types. Both employee subclasses implement `pay()`, so the reporting loop needs no type-specific branches. A salaried employee returns a fixed monthly amount; an hourly employee multiplies hours by rate.

The base implementation raises `NotImplementedError` to make its required behavior explicit. This is a small teaching example rather than a payroll system.

## Complete code

[Open the runnable example](../../exercises/level2/module02_inheritance.py). This code is a prepared educational reference, not a claim of original learner authorship.

From the repository root:

```bash
python3 exercises/level2/module02_inheritance.py
```

Expected output:

```text
Alex: 30000.00
Mira: 10000.00
Total: 40000.00
```

## Module exam

[Exam exercise and code provenance](../../exams/Level-2/README.md#module-2). The complete code above can be run and inspected alongside the learning explanation.
