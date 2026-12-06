# Chapter 6 - Object-Oriented Programming (OOP) in Python

This chapter covers the foundations of Object-Oriented Programming (OOP): classes, objects, constructors, and the 4 fundamental pillars (Encapsulation, Abstraction, Inheritance, and Polymorphism).

## Topics Covered
- Introduction to OOP & Advantages over Procedural Programming
- Classes, Objects, and the `__init__` constructor
- The `self` reference, instance attributes vs class attributes
- Instance methods, class methods (`@classmethod`), and static methods (`@staticmethod`)
- Encapsulation: Public, Protected (`_`), and Private (`__`) attributes, getters & setters
- Abstraction: Abstract Base Classes (`ABC`) and `@abstractmethod`
- Inheritance: Single, Multiple, Multilevel, and the `super()` function
- Polymorphism: Method overriding, duck typing, and operator overloading
- Magic / Dunder Methods: `__str__`, `__repr__`, `__add__`, `__eq__`, `__lt__`, `__len__`, `__getitem__`, `__call__`, and `@dataclass` (`dunder_magic_methods.py`)

## Files in this Chapter
- `Staticvar.py`: Classroom practice on static variable modifications and local variable scope isolation.
- `static_vs_local_vs_instance.py`: Master demo covering 6 declaration places of static variables, accessing, shadowing traps, and local variable stack lifetimes.
- `static_and_local_variables.md`: 10-section comprehensive study notes on Static, Instance, and Local variables with comparison tables and Q&A.
- `student.py`: Quick student practice on setting, accessing, and deleting instance variables.
- `practice.py`: Hands-on practice exercises on variable declaration, single shared values, and deletion.
- `assignment.py`: 5 comprehensive assignment problems covering variable declaration locations, deletion, static memory optimization, and local variable scoping.
- `instance_variables.py`: Complete guide to declaring (3 places), accessing (2 places), and deleting (2 places) instance variables.
- `instance_variables.md`: 10-section study notes on instance variable lifecycle, `__dict__` namespaces, and Q&A.
- `types_of_variables.py`: Detailed demo of Static, Instance, and Local variables + Why and when to use a single shared value.
- `types_of_variables.md`: 10-section study notes on memory savings, data consistency, and decision flowchart.
- `constructors.py`: Default, non-parameterized, parameterized constructors, default values, and `self` memory proof.
- `constructors.md`: 10-section study notes on constructors, types, lifecycle, and Q&A.
- `oop_methods.py`: Practical demonstration of Instance methods, Class methods (`@classmethod`), and Static methods (`@staticmethod`).
- `oop_methods.md`: 10-section comprehensive guide comparing the three method types with factory patterns.
- `variables_in_oop.py`: Instance vs class/static variables, namespaces (`__dict__`), and attribute shadowing.
- `variables_in_oop.md`: 10-section study notes on memory allocation, resolution order, and mutable variable traps.
- `types_of_inheritance.py`: Single, Multilevel, Multiple (with Diamond problem & MRO), Hierarchical, and Hybrid inheritance.
- `types_of_inheritance.md`: 10-section guide on all 5 inheritance types, C3 MRO linearization, and `super()`.
- `class_and_objects.py`: Demonstrates class definitions, constructors, instance/class variables, and methods.
- `encapsulation.py`: Data hiding, private attributes, name mangling, and properties (`@property`).
- `abstraction.py`: Designing contracts with `ABC` and enforced abstract methods.
- `inheritance.py`: Single, multiple, multilevel inheritance, and `super()`.
- `polymorphism.py`: Method overriding and polymorphic function dispatch.
- `dunder_magic_methods.py`: Operator overloading (`Vector2D`), container dunders (`Playlist`), callable objects (`__call__`), and `@dataclass`.
- `dunder_magic_methods.md`: 10-section study guide covering `__str__` vs `__repr__`, `NotImplemented`, pitfalls, and practice Q&As.
- `oop_advantages.md`: 10-section study notes on OOP concepts, advantages, and practice Q&A.
- `oop_principles.md`: 10-section comprehensive guide on the 4 pillars with diagrams and questions.

## How to Run
```bash
python class_and_objects.py
```
