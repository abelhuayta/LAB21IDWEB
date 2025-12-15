class Libro:
    def __init__(self, t, a, y):
        self.t = t
        self.a = a
        self.y = y
        self.d = True
    def prestar(self):
        if self.d:
            self.d = False
            return True
        return False
    def __str__(self):
        return f"{self.t} - {self.a} ({'Disponible' if self.d else 'Prestado'})"

class LibroDigital(Libro):
    def __init__(self, t, a, y, f, s):
        super().__init__(t, a, y)
        self.f = f
        self.s = s
    def prestar(self):
        return True

class Biblioteca:
    def __init__(self):
        self.libros = []
    def agregar(self, l):
        self.libros.append(l)
    def listar(self):
        for l in self.libros:
            print(l)
    def prestar(self, titulo):
        for l in self.libros:
            if l.t == titulo:
                return l.prestar()
        return False
    def buscar_autor(self, autor):
        return [l for l in self.libros if l.a == autor]

b = Biblioteca()
b.agregar(Libro("1984","Orwell",1949))
b.agregar(Libro("El Principito","Saint",1943))
b.agregar(Libro("It","King",1986))
b.agregar(LibroDigital("Clean Code","Martin",2008,"PDF",5))
b.agregar(LibroDigital("Python","Matthes",2016,"EPUB",8))

b.listar()
print(b.prestar("1984"))
print(b.prestar("1984"))
for _ in range(5):
    print(b.prestar("Clean Code"))
print(b.buscar_autor("Orwell"))
