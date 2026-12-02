# Level 2 — Module 6: Modules and Packages

[Module index](README.md) · [Topic overview](../../PROGRESS.md)

## Explanation

A module is a Python file. A package groups related modules and can expose a small public interface through `__init__.py`.

The inventory example separates calculation, formatting, and the application entry point. `report.py` uses the relative import `from .calculations import calculate_total`. The package initializer exports `generate_report`, and `main.py` imports it from `inventory`.

Run the entry-point script using the command below; do not run `report.py` directly because its relative import expects a package context. The main guard keeps the demonstration from running on import.

The fictional inventory value is 10 × 4 + 50 × 2 + 5 × 3 = 155. The prepared version validates matching item keys and nonnegative quantities/prices. It is based on the inventory exam exercise recorded in the learning session.

## Complete code

[Open the runnable example](../../exercises/level2/module06_packages/main.py). This code is a prepared educational reference, not a claim of original learner authorship.

From the repository root:

```bash
python3 exercises/level2/module06_packages/main.py
```

Expected output:

```text
===== INVENTORY REPORT =====
Total Inventory Value: INR 155
```

## Module exam

[Exam exercise and code provenance](../../exams/Level-2/README.md#module-6). The complete code above can be run and inspected alongside the learning explanation.
