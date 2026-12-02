# Python topics studied

A growing collection of Python learning notes and illustrative examples.

Published scope: **Python Level 1 topics**, related introductory data concepts, and **Level 2 lesson notes and complete examples for Modules 1–8**. This guide describes the material included here; it is not a certification of complete curriculum coverage.

## Learning guide

| Topic | What the notes explain | Runnable example |
| --- | --- | --- |
| [Foundations and loops](notes/Level%201/fundamentals_and_loops.md) | Variables, output, type conversion, percentages, conditions, modulo, counters, and accumulators | [Even numbers](exercises/session_review/even_numbers.py), [student result](exercises/session_review/student_result.py) |
| [Exceptions and file management](notes/Level%201/files_and_exceptions.md) | Error handling, paths, text modes, reading methods, CSV headers, and JSON storage | [File formats](exercises/session_review/file_formats.py) |
| [Collections and functions](notes/Level%201/03_collections_and_functions.md) | Lists, tuples, sets, dictionaries, function parameters, return values, loops, and empty-input handling | [Collection functions](exercises/session_review/function_tools.py) |
| [Data visualization](notes/Level%201/05_data_visualization.md) | Line styling, heatmaps, histograms, and boxplot summaries | Concept notes and chart-selection guide |

## Level 2 Modules 1–8

| Module | Topic | Code |
| --- | --- | --- |
| 1 | [Object-Oriented Programming](notes/Level-2/oop.md) | [Runnable example](exercises/level2/module01_objects.py) |
| 2 | [Inheritance and Polymorphism](notes/Level-2/inheritance_and_polymorphism.md) | [Runnable example](exercises/level2/module02_inheritance.py) |
| 3 | [Encapsulation and Abstraction](notes/Level-2/encapsulation_and_abstraction.md) | [Runnable example](exercises/level2/module03_encapsulation.py) |
| 4 | [Advanced Functions and Decorators](notes/Level-2/advanced_functions_and_decorators.md) | [Runnable example](exercises/level2/module04_decorators.py) |
| 5 | [Iterators and Generators](notes/Level-2/iterators_and_generators.md) | [Runnable example](exercises/level2/module05_iteration.py) |
| 6 | [Modules and Packages](notes/Level-2/modules_and_packages.md) | [Runnable example](exercises/level2/module06_packages/main.py) |
| 7 | [Comprehensions and Functional Programming](notes/Level-2/comprehensions_and_functional_programming.md) | [Runnable example](exercises/level2/module07_functional.py) |
| 8 | [Context Managers and Advanced File Operations](notes/Level-2/context_managers_and_files.md) | [Runnable example](exercises/level2/module08_context_managers.py) |

[Module exam notes](exams/Level-2/README.md) connect understanding checks with complete reference code and distinguish recorded exercises from illustrative implementations. Published coverage is not an assertion that every exam has a verified final result.

## Running the examples

From the repository root:

```bash
python3 exercises/session_review/even_numbers.py
python3 exercises/session_review/student_result.py
python3 exercises/session_review/file_formats.py
python3 exercises/session_review/function_tools.py
```

On Windows, use `py` if `python3` is unavailable. These four scripts use only the standard library and fictional sample data. The file example works inside an automatically cleaned temporary folder.

## About this collection

The notes describe topics studied. The code examples were prepared as educational illustrations for this repository; they are not presented as learner-authored programs. Topic coverage and example output are distinct from a claim of independently assessed mastery or completion of every exercise.

The general [roadmap](ROADMAP.md) and [templates](templates/daily-log.md) remain available for organizing future learning. This guide is arranged by topic so readers can move between an explanation and its example easily.
