def zbroji(a, b):
    return a + b


def oduzmi(a, b):
    return a - b


def main():
    print("Kalkulator v1")
    a = float(input("Prvi broj: "))
    op = input("Operacija (+, -): ")
    b = float(input("Drugi broj: "))
    if op == "+":
        print("Rezultat:", zbroji(a, b))
    elif op == "-":
        print("Rezultat:", oduzmi(a, b))
    else:
        print("Nepoznata operacija")


if __name__ == "__main__":
    main()