import math
from abc import ABC, abstractmethod

class Figura(ABC):
    @abstractmethod
    def area(self): pass
    @abstractmethod
    def perimetro(self): pass

class Rectangulo(Figura):
    def __init__(self, a, b):
        self.a = a
        self.b = b
    def area(self):
        return self.a * self.b
    def perimetro(self):
        return 2 * (self.a + self.b)

class Triangulo(Figura):
    def __init__(self, a, b, c):
        self.a, self.b, self.c = a, b, c
    def area(self):
        s = (self.a + self.b + self.c) / 2
        return math.sqrt(s*(s-self.a)*(s-self.b)*(s-self.c))
    def perimetro(self):
        return self.a + self.b + self.c

class Circulo(Figura):
    def __init__(self, r):
        self.r = r
    def area(self):
        return math.pi * self.r**2
    def perimetro(self):
        return 2 * math.pi * self.r

figuras = [Rectangulo(4,3), Triangulo(3,4,5), Circulo(2)]
for f in figuras:
    print(type(f).__name__, f.area(), f.perimetro())
