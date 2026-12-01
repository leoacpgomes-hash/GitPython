import sys


def calcular(opcao: str, a: float, b: float) -> float:
    if opcao == "1":
        return a + b
    if opcao == "2":
        return a - b
    if opcao == "3":
        return a * b
    if opcao == "4":
        if b == 0:
            raise ZeroDivisionError("Divisão por zero não é permitida.")
        return a / b
    raise ValueError(f"Opção inválida: {opcao!r}")


def ler_float(msg: str) -> float:
    while True:
        raw = input(msg).strip().replace(",", ".")
        try:
            return float(raw)
        except ValueError:
            print("Entrada inválida: digite um número.")


def executar_interativo() -> None:
    while True:
        print("\n--- Menu de Operações ---")
        print("1 - Somar")
        print("2 - Subtrair")
        print("3 - Multiplicar")
        print("4 - Dividir")
        print("0 - Sair")

        opcao = input("Opção: ").strip()
        if opcao == "0":
            print("Saindo...")
            break
        if opcao not in {"1", "2", "3", "4"}:
            print("Opção inválida. Escolha entre 0 e 4.")
            continue

        a = ler_float("Primeiro número: ")
        b = ler_float("Segundo número: ")

        try:
            resultado = calcular(opcao, a, b)
            print(f"Resultado: {resultado}")
        except ZeroDivisionError as err:
            print(f"Erro: {err}")


def executar_testes() -> None:
    print("=== Testes Exercício 05 (Menu de Operações) ===")
    validos = [
        ("Soma válida", "1", 10, 5, 15),
        ("Subtração válida", "2", 10, 3, 7),
        ("Multiplicação válida", "3", 4, 6, 24),
        ("Divisão válida", "4", 15, 3, 5),
        ("Fronteira (soma com zero)", "1", 0, 0, 0),
        ("Fronteira (números negativos)", "2", -5, -10, 5),
    ]
    for rotulo, op, a, b, esperado in validos:
        obtido = calcular(op, a, b)
        print(f"[{rotulo}] op={op}, a={a}, b={b} -> {obtido} (esperado {esperado})")

    # Inválidas / casos de erro
    for rotulo, op, a, b in [
        ("Inválida (divisão por zero)", "4", 10, 0),
        ("Inválida (opção inexistente)", "9", 2, 3),
        ("Fronteira (opção vazia)", "", 2, 3),
    ]:
        try:
            calcular(op, a, b)
            print(f"[{rotulo}] -> FALHOU (deveria lançar erro)")
        except (ZeroDivisionError, ValueError) as err:
            print(f"[{rotulo}] op={op!r}, a={a}, b={b} -> erro tratado: {err}")


if __name__ == "__main__":
    if "--test" in sys.argv:
        executar_testes()
    else:
        executar_interativo()