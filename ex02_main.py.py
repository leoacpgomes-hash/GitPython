import sys


def calcular_media_e_situacao(notas: list[float]) -> tuple[float, str]:
    if len(notas) != 4:
        raise ValueError("É obrigatório informar exatamente 4 notas.")

    for nota in notas:
        if isinstance(nota, bool) or not isinstance(nota, (int, float)) or not (0.0 <= nota <= 10.0):
            raise ValueError(f"Nota fora do intervalo permitido [0..10]: {nota}")

    media = sum(notas) / 4.0

    if media >= 6.0:
        situacao = "Aprovado"
    elif media >= 4.0:
        situacao = "Recuperação"
    else:
        situacao = "Reprovado"

    return media, situacao


def executar_interativo() -> None:
    notas = []
    for i in range(1, 5):
        while True:
            entrada = input(f"Digite a {i}ª nota (0 a 10): ").strip().replace(",", ".")
            try:
                valor = float(entrada)
                if not (0.0 <= valor <= 10.0):
                    print("Erro: digite uma nota entre 0 e 10.")
                    continue
                notas.append(valor)
                break
            except ValueError:
                print("Erro: entrada não numérica.")

    media, situacao = calcular_media_e_situacao(notas)
    print(f"Média: {media:.2f} | Situação: {situacao}")


def executar_testes() -> None:
    casos = [
        ("Válida (aprovado)", [8.0, 7.5, 9.0, 8.5]),
        ("Fronteira (média exata 6.0)", [6.0, 6.0, 6.0, 6.0]),
        ("Fronteira (média exata 4.0)", [4.0, 4.0, 4.0, 4.0]),
        ("Fronteira (notas 0.0 e 10.0)", [0.0, 10.0, 0.0, 10.0]),
        ("Válida (reprovado)", [2.0, 3.0, 3.5, 2.5]),
        ("Inválida (nota > 10)", [10.1, 7.0, 8.0, 6.0]),
        ("Inválida (nota negativa)", [-0.1, 7.0, 8.0, 6.0]),
    ]

    print("=== Testes Exercício 02 (Calculadora de Média) ===")
    for rotulo, notas in casos:
        try:
            media, sit = calcular_media_e_situacao(notas)
            print(f"[{rotulo}] notas={notas} -> média={media:.2f}, situação={sit}")
        except ValueError as err:
            print(f"[{rotulo}] notas={notas} -> ERRO: {err}")


if __name__ == "__main__":
    if "--test" in sys.argv:
        executar_testes()
    else:
        executar_interativo()