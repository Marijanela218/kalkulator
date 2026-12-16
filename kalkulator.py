def zbroji(a, b):
    return a + b


def oduzmi(a, b):
    return a - b

def pomnozi(a, b):
    return a * b
def korijen(a):
    return a ** 0.5

def podijeli(a, b):
    if b == 0:
        raise ValueError("Dijeljenje s nulom nije dopušteno")
    return a / b
def potenciraj(a, b):
    return a ** b

def main():
    print("=== Dobrodošli u Python kalkulator ===")
    a = float(input("Prvi broj: "))
    op = input("Operacija (+, -): ")
    b = float(input("Drugi broj: "))
    if op == "+":
        print("Rezultat:", zbroji(a, b))
    elif op == "-":
        print("Rezultat:", oduzmi(a, b))
    elif op == "*":
        print("Rezultat:", pomnozi(a, b))
    elif op == "/":
        print("Rezultat:", podijeli(a, b))
    elif op == "^":
        print("Rezultat:", potenciraj(a, b))
    else:
        print("Nepoznata operacija")


if __name__ == "__main__":
    main()