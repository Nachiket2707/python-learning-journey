# Level 2 — Module 8: Context Managers and Advanced File Operations

[Module index](README.md) · [Topic overview](../../PROGRESS.md)

## Explanation

A context manager controls setup and cleanup around a `with` block. Its `__enter__()` method supplies the value bound after `as`. After a successful entry, `__exit__()` runs when the block finishes, including when the block raises an exception. If entering itself fails, the manager must handle any partially acquired resources.

`ManagedFile` opens a UTF-8 text file, closes it on exit, and returns `False` so exceptions continue to the caller. Returning a truthy value would suppress an exception. The example deliberately raises and catches a `ValueError` outside the block, then checks that the file closed.

`@contextmanager` expresses the protocol with a generator. Code before `yield` sets up the activity; the `finally` block runs its finishing action even when the body raises. The generator must yield exactly once.

The runnable reference implements the recorded managed-student-file exam brief: write, append, read, and verify exception propagation and cleanup. It also copies text using two managed files and performs a small CSV-to-JSON round trip. CSV fields are converted from text to integers before saving structured records.

All files live in an automatically cleaned temporary folder. No personal files are overwritten. The exam note links a complete reference solution; publishing it does not claim a graded personal submission.

## Complete code

[Open the runnable example](../../exercises/level2/module08_context_managers.py). This code is a prepared educational reference, not a claim of original learner authorship.

From the repository root:

```bash
python3 exercises/level2/module08_context_managers.py
```

Expected output:

```text
Starting: Report generation
Alex: 85
Priya: 90
Finished: Report generation
Exception propagated
File closed: True
Copy matches: True
Structured records: [{'name': 'Alex', 'marks': 85}, {'name': 'Priya', 'marks': 90}]
```

## Module exam

[Exam exercise and code provenance](../../exams/Level-2/README.md#module-8). The complete code above can be run and inspected alongside the learning explanation.
