# python-oop-practice

A comprehensive, hands-on Python study repository featuring **30 Object-Oriented Programming (OOP) practice questions** designed to build real intuition—from core class syntax and encapsulation to dunder methods, modern Python features, design patterns, and small end-to-end systems.

Whether you are sharpening fundamentals for coursework, brushing up for technical interviews, or building cleaner architecture habits for larger Python projects, this repo treats OOP as a design tool rather than a checklist of textbook buzzwords.

---

## What This Repo Is About

Most OOP exercises stop at shallow `Animal` and `Dog` demos. **python-oop-practice** focuses on **30 practical prompts** that force you to think about:

- State ownership and mutability (`__init__`, instance vs. class attributes, `self`)
- Method boundaries (instance methods, `@classmethod` factories, `@staticmethod` helpers)
- Data protection and invariants (`@property`, validation, controlled updates)
- Code reuse without bloat (single/multiple inheritance, `super()`, MRO, composition, mixins)
- Contracts and flexibility (duck typing, `abc`, `Protocol`, polymorphism)
- Pythonic ergonomics (`__repr__`, `__str__`, `__eq__`, operator overloading, context managers)
- Modern Python OOP (`dataclasses`, `slots`, `Enum`, typing)
- Applied design (small CLI models, state tracking, registries, strategies, refactoring)

---

## The 30 OOP Questions Roadmap

### Tier 1: Foundations & State (Q01–Q05)
1. **Q01 — Entity Modeling:** Design a `Book` or `Product` class with validated defaults and clean string output.
2. **Q02 — Shared vs. Instance State:** Track total created objects and per-instance metadata without cross-contamination.
3. **Q03 — Alternative Constructors:** Build `@classmethod` parsers (e.g., from CSV strings, dicts, or JSON payloads).
4. **Q04 — Pure Helpers:** Separate stateless formatting or validation logic using `@staticmethod`.
5. **Q05 — Guarded Attributes:** Convert public fields into `@property` getters/setters that reject invalid states.

### Tier 2: Equality, Ordering & Data Model (Q06–Q11)
6. **Q06 — Debugging vs. Display:** Implement distinct `__repr__` (unambiguous) and `__str__` (user-facing) representations.
7. **Q07 — Value Equality:** Define `__eq__` and understand when `__hash__` must also be implemented or disabled.
8. **Q08 — Rich Comparisons:** Support sorting (`__lt__`, `functools.total_ordering`) for domain objects like tasks or versions.
9. **Q09 — Arithmetic Overloading:** Implement vector, money, or matrix-like `+`, `-`, and `*` operations safely.
10. **Q10 — Container Behavior:** Support `len()`, indexing (`__getitem__`), membership (`__contains__`), and iteration.
11. **Q11 — Callable Objects:** Use `__call__` to build configurable evaluators, filters, or retry policies.

### Tier 3: Inheritance, MRO & Composition (Q12–Q18)
12. **Q12 — Cooperative `super()`:** Wire multi-level inheritance chains so initialization never skips a base class.
13. **Q13 — Diamond & MRO:** Inspect and predict method resolution order using `__mro__` and `mro()`.
14. **Q14 — Composition Over Inheritance:** Replace a rigid subclass hierarchy with composed components (e.g., auth, storage, logger).
15. **Q15 — Mixins:** Add reusable capabilities (serialization, timestamps, audit hooks) cleanly.
16. **Q16 — Template Method:** Lock an execution skeleton in a base class while letting subclasses customize specific steps.
17. **Q17 — Hook & Override Discipline:** Prevent accidental regressions when overriding methods that maintain invariants.
18. **Q18 — Legacy Refactoring:** Take a tangled inheritance tree and refactor it into smaller, composable units.

### Tier 4: Abstraction, Polymorphism & Modern Python (Q19–Q24)
19. **Q19 — Abstract Base Classes:** Enforce required interfaces with `abc.ABC` and `@abstractmethod`.
20. **Q20 — Structural Subtyping:** Use `typing.Protocol` for duck-typed plugins without forcing inheritance.
21. **Q21 — Context Managers:** Implement `__enter__` and `__exit__` (and compare with `@contextlib.contextmanager`) for cleanup guarantees.
22. **Q22 — Dataclasses in Action:** Refactor boilerplate classes into `@dataclass`, using `field(default_factory=...)` and `frozen=True`.
23. **Q23 — Memory & Slots:** Compare standard `__dict__` instances against `__slots__` / `slots=True` for high-volume objects.
24. **Q24 — Domain Enums:** Replace magic strings/ints with `Enum`, `IntEnum`, or `StrEnum` plus behavior methods.

### Tier 5: Applied Design & Mini-Systems (Q25–Q30)
25. **Q25 — Strategy Pattern:** Swap pricing, routing, or compression algorithms at runtime.
26. **Q26 — Factory & Registry:** Register and instantiate handlers dynamically by key or config.
27. **Q27 — Observer / Event Bus:** Decouple publishers from subscribers with clean event dispatch.
28. **Q28 — State Machine:** Model lifecycle transitions (e.g., draft, review, published, archived) with invalid-transition guards.
29. **Q29 — Undo / Command Stack:** Record reversible operations with history replay and rollback.
30. **Q30 — Capstone Domain Model:** Combine encapsulation, protocols, exceptions, and serialization into a cohesive mini-system (e.g., inventory, ledger, or task engine).

---

## How to Use This Repo

- **Solve before peeking:** Attempt each of the 30 questions from scratch first, then compare trade-offs.
- **Write tests for edge cases:** Verify negative values, empty collections, immutability, and invalid state transitions.
- **Track mastery:** Mark each question as *Drafted*, *Tested*, or *Refactored* as your design instincts mature.
- **Keep diffs focused:** One concept or improvement per commit so your learning history stays readable.

## Design Principles Followed Here

- **Explicit invariants:** Invalid objects should fail fast rather than silently corrupting downstream logic.
- **Shallow hierarchies:** Prefer composition and protocols over deep, fragile inheritance trees.
- **Readable contracts:** Favor clear types, concise docstrings, and predictable side effects.
- **Honest trade-offs:** Note where plain functions or modules beat classes—good OOP also knows when *not* to use a class.

## Contributing & Feedback

This is a personal practice repository, and improvements are always welcome. If you have sharper problem prompts, tricky edge cases, or cleaner Pythonic idioms for any of the 30 questions, feel free to open an issue or submit a pull request.
