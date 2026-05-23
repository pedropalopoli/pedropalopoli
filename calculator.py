def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Divisão por zero não é permitida.")
    return a / b


def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Entrada inválida. Por favor, digite um número.")


def main():
    operations = {
        "1": ("+", add),
        "2": ("-", subtract),
        "3": ("*", multiply),
        "4": ("/", divide),
    }

    print("=== Calculadora Python ===")

    while True:
        print("\nOperações disponíveis:")
        print("  1 - Adição (+)")
        print("  2 - Subtração (-)")
        print("  3 - Multiplicação (*)")
        print("  4 - Divisão (/)")
        print("  0 - Sair")

        choice = input("\nEscolha uma operação: ").strip()

        if choice == "0":
            print("Encerrando calculadora. Até mais!")
            break

        if choice not in operations:
            print("Opção inválida. Tente novamente.")
            continue

        symbol, operation = operations[choice]

        a = get_number("Digite o primeiro número: ")
        b = get_number("Digite o segundo número: ")

        try:
            result = operation(a, b)
            print(f"\nResultado: {a} {symbol} {b} = {result}")
        except ValueError as e:
            print(f"Erro: {e}")


if __name__ == "__main__":
    main()
