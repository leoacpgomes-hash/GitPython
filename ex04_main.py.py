import sys


def contar_categorias(status_lista: list[str]) -> dict[str, int]:
    contagem = {
        "aprovados": 0,
        "pendentes": 0,
        "cancelados": 0,
        "outros": 0,
    }
    aliases = {
        "aprovado": "aprovados",
        "aprovados": "aprovados",
        "pendente": "pendentes",
        "pendentes": "pendentes",
        "cancelado": "cancelados",
        "cancelados": "cancelados",
    }

    for item in status_lista:
        if not isinstance(item, str) or not item.strip():
            contagem["outros"] += 1
            continue
        chave = item.strip().lower()
        categoria = aliases.get(chave, "outros")
        contagem[categoria] += 1

    return contagem


def executar_testes() -> None:
    casos = [
        ("Válida (lista mista)", ["aprovado", "pendente", "cancelado", "aprovado", "pendente"]),
        ("Fronteira (lista vazia)", []),
        ("Fronteira (maiúsculas e espaços)", ["  APROVADO ", "Pendente", "  CANCELADO  "]),
        ("Inválida (status desconhecido / vazio)", ["em_analise", "", "   ", "rejeitado"]),
    ]

    print("=== Testes Exercício 04 (Contagem por Categoria) ===")
    for rotulo, lista in casos:
        print(f"[{rotulo}] {lista} -> {contar_categorias(lista)}")


if __name__ == "__main__":
    if "--test" in sys.argv:
        executar_testes()
    else:
        lista_fixa = ["aprovado", "pendente", "cancelado", "aprovado", "cancelado", "pendente"]
        print("Lista fixa:", lista_fixa)
        print("Contagem:", contar_categorias(lista_fixa))