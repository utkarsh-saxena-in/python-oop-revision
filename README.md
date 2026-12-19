# python-oop-practice

A hands-on repository dedicated to practicing **Object-Oriented Programming (OOP)** concepts in Python—from foundational classes and dunder methods to design patterns and mini-projects.

## Topics Covered

- **Classes & Objects:** Attributes, constructors (`__init__`), instance vs. class state, and `self`
- **Methods:** Instance methods, `@classmethod`, and `@staticmethod`
- **Encapsulation:** Naming conventions, properties (`@property`), and controlled mutation
- **Inheritance & Composition:** Single/multiple inheritance, `super()`, MRO, and "has-a" design
- **Polymorphism & Abstraction:** Duck typing, `abc` module, interfaces, and protocols
- **Data Model (Dunder Methods):** `__repr__`, `__str__`, `__eq__`, operator overloading, and context managers
- **Modern Python OOP:** `dataclasses`, `slots`, enums, and type hints
- **Design Patterns & Mini-Projects:** Factory, Strategy, Observer, and small CLI/domain models

## Suggested Repository Structure

```text
python-oop-practice/
├── 01_basics/
│   ├── classes_and_objects.py
│   └── methods_and_state.py
├── 02_encapsulation/
│   └── properties_and_validation.py
├── 03_inheritance_and_composition/
│   ├── inheritance_mro.py
│   └── composition_examples.py
├── 04_polymorphism_and_abc/
│   └── interfaces_and_protocols.py
├── 05_dunder_and_dataclasses/
│   ├── operator_overloading.py
│   └── dataclasses_demo.py
├── 06_patterns_and_projects/
│   └── bank_account_system.py
└── tests/
    └── test_oop.py
```

## Getting Started

### Prerequisites

- Python 3.10+ (recommended for modern typing and `match`/dataclass ergonomics)

### Run a Practice Script

```bash
git clone [https://github.com/](https://github.com/)<your-username>/python-oop-practice.git
cd python-oop-practice
python 01_basics/classes_and_objects.py
```

### Run Tests (Optional)

```bash
pytest
```

## Practice Workflow

1. Pick one concept and write a small, realistic domain model (avoid contrived `Animal`/`Dog` only examples).
2. Add type annotations and docstrings.
3. Verify invariants with tests or assertions.
4. Refactor duplicated logic using composition, mixins, or protocols before reaching for deep inheritance.

## Contributing / Notes

Personal study repo—feel free to open issues or PRs if you spot edge cases, Pythonic refactors, or better exercises.
