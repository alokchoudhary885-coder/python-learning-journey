"""
Chapter 6 - OOP: Dunder (Magic) Methods & Operator Overloading
================================================================
Demonstrates Python's special double-underscore ("dunder") methods that let
custom classes behave like native Python objects:
1. String Representation   - __repr__ (developer/debug) vs __str__ (user-friendly)
2. Operator Overloading    - __add__ (+), __sub__ (-), __mul__ (*), __eq__ (==), __lt__ (<)
3. Container Protocol      - __len__ (len()), __getitem__ (indexing/slicing), __contains__ (in)
4. Callable Objects        - __call__ (making an instance callable like a function)
5. Modern Shortcut         - @dataclass for automatic __init__, __repr__, and __eq__

Author: Alok Choudhary
Repository: python-learning-journey
"""

from dataclasses import dataclass
from typing import Union


def section(title: str) -> None:
    print(f"\n{'=' * 70}")
    print(f"  {title.upper()}")
    print(f"{'=' * 70}")


# ----------------------------------------------------------------------
# 1. __repr__ vs __str__ & Arithmetic Operator Overloading (Vector2D)
# ----------------------------------------------------------------------
section("1. __repr__, __str__, and Arithmetic Operators (+, -, *, ==, <)")


class Vector2D:
    """2D mathematical vector supporting native Python operators."""

    def __init__(self, x: float, y: float) -> None:
        self.x = x
        self.y = y

    def __repr__(self) -> str:
        # Unambiguous developer representation (ideally valid Python syntax)
        return f"Vector2D(x={self.x}, y={self.y})"

    def __str__(self) -> str:
        # Human-friendly representation for print() and f-strings
        return f"({self.x}, {self.y})"

    def __add__(self, other: "Vector2D") -> "Vector2D":
        if not isinstance(other, Vector2D):
            return NotImplemented
        return Vector2D(self.x + other.x, self.y + other.y)

    def __sub__(self, other: "Vector2D") -> "Vector2D":
        if not isinstance(other, Vector2D):
            return NotImplemented
        return Vector2D(self.x - other.x, self.y - other.y)

    def __mul__(self, scalar: Union[int, float]) -> "Vector2D":
        if not isinstance(scalar, (int, float)):
            return NotImplemented
        return Vector2D(self.x * scalar, self.y * scalar)

    def magnitude(self) -> float:
        return (self.x ** 2 + self.y ** 2) ** 0.5

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Vector2D):
            return False
        return self.x == other.x and self.y == other.y

    def __lt__(self, other: "Vector2D") -> bool:
        if not isinstance(other, Vector2D):
            return NotImplemented
        return self.magnitude() < other.magnitude()


v1 = Vector2D(3, 4)
v2 = Vector2D(1, 2)

print(f"str(v1)       : {v1}")
print(f"repr(v1)      : {repr(v1)}")
print(f"v1 + v2       : {v1 + v2}")
print(f"v1 - v2       : {v1 - v2}")
print(f"v1 * 3        : {v1 * 3}")
print(f"v1 == v2      : {v1 == v2}")
print(f"v2 < v1 (mag) : {v2 < v1} (|{v2}|={v2.magnitude():.2f} < |{v1}|={v1.magnitude():.2f})")


# ----------------------------------------------------------------------
# 2. Container Dunder Methods: __len__, __getitem__, __contains__
# ----------------------------------------------------------------------
section("2. Container Protocol: len(), Indexing [] & 'in' Keyword")


class Playlist:
    """Custom playlist class behaving like an indexed Python collection."""

    def __init__(self, title: str, songs: list[str]) -> None:
        self.title = title
        self._songs = list(songs)

    def __len__(self) -> int:
        return len(self._songs)

    def __getitem__(self, index: Union[int, slice]) -> Union[str, list[str]]:
        return self._songs[index]

    def __contains__(self, song: str) -> bool:
        return song.lower() in (s.lower() for s in self._songs)


coding_mix = Playlist("Focus Coding", ["Lo-Fi Beats", "Deep Synth", "Night Drive", "Rain Code"])
print(f"Playlist length (len)        : {len(coding_mix)} songs")
print(f"First track (coding_mix[0])  : {coding_mix[0]}")
print(f"Slice (coding_mix[1:3])      : {coding_mix[1:3]}")
print(f"'deep synth' in coding_mix?  : {'deep synth' in coding_mix}")


# ----------------------------------------------------------------------
# 3. Callable Instances with __call__
# ----------------------------------------------------------------------
section("3. Callable Objects with __call__")


class DiscountCalculator:
    """Stateful object that can be called directly like a function."""

    def __init__(self, rate_percent: float) -> None:
        self.rate_percent = rate_percent

    def __call__(self, price: float) -> float:
        return round(price * (1 - self.rate_percent / 100), 2)


festival_offer = DiscountCalculator(15.0)
print(f"Is festival_offer callable? {callable(festival_offer)}")
print(f"Price Rs. 2000 after 15% off -> Rs. {festival_offer(2000)}")


# ----------------------------------------------------------------------
# 4. Modern Python Shortcut: @dataclass
# ----------------------------------------------------------------------
section("4. Modern Shortcut: @dataclass Auto-Generates Dunder Methods")


@dataclass(frozen=True)
class Product:
    sku: str
    name: str
    price: float


p1 = Product("SKU-101", "Mechanical Keyboard", 3499.0)
p2 = Product("SKU-101", "Mechanical Keyboard", 3499.0)
print(f"Auto __repr__ : {p1}")
print(f"Auto __eq__   : {p1 == p2}")

print("\nAll Dunder & Magic Method demonstrations executed successfully!")
