import sys


def processar_venda(valor: float, vendas_atuais: list[float]) -> tuple[str, bool]:
    """Retorna (mensagem, deve_encerrar)."""
    if valor == -1:
        return "Encerrando leitura de vendas.", True
    if valor < 0:
        return "Valor negativo inválido (apenas -1 encerra). Ignorado.", False

    vendas_atuais.append(valor)
    return f"Venda de R$ {valor:.2f} registrada.", False


def resumo_vendas(vendas: list[float]) -> dict:
    qtd = len(vendas)
    if qtd == 0:
        return {"quantidade": 0, "soma": 0.0, "media": 0.0}
    soma = sum(vendas)
    return {"quantidade": qtd, "soma": soma, "media": soma / qtd}


def executar_interativo() -> None:
    vendas: list[float] = []
    print("Digite os valores das vendas (-1 para encerrar):")
    while True:
        entrada = input("Valor: ").strip().replace(",", ".")
        try:
            valor = float(entrada)
        except ValueError:
            print("Entrada inválida: digite um número.")
            continue

        msg, encerrar = processar_venda(valor, vendas)
        print(msg)
        if encerrar:
            break

    res = resumo_vendas(vendas)
    print(f"Quantidade: {res['quantidade']} | Soma: R$ {res['soma']:.2f} | Média: R$ {res['media']:.2f}")


def executar_testes() -> None:
    print("=== Testes Exercício 03 (Relatório de Vendas) ===")
    # Caso vazio (fronteira encerra logo no início)
    print("[Fronteira - sem vendas] ->", resumo_vendas([]))

    # Simulação com válidas, fronteira (0.0 e -1) e inválidas (-5, -0.01)
    vendas = []
    entradas_teste = [150.0, 0.0, -5.0, -0.01, 250.0, -1.0]
    for val in entradas_teste:
        msg, enc = processar_venda(val, vendas)
        print(f"  entrada={val} -> {msg}")
        if enc:
            break

    print("[Resultado final] ->", resumo_vendas(vendas))


if __name__ == "__main__":
    if "--test" in sys.argv:
        executar_testes()
    else:
        executar_interativo()