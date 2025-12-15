class OperadorInvalido(Exception): pass

def calcular(exp):
    a, op, b = exp.split()
    x = float(a)
    y = float(b)
    if op not in "+-*/":
        raise OperadorInvalido()
    if op == "/" and y == 0:
        raise ZeroDivisionError()
    return eval(f"{x}{op}{y}")

try:
    print(calcular(input()))
except ZeroDivisionError:
    print("Division por cero")
except OperadorInvalido:
    print("Operador invalido")
except ValueError:
    print("Valores invalidos")
