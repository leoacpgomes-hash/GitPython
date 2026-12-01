import sys


def validar_cadastro(nome: str, idade: int, email: str) -> dict:
    erros = []
    nome_limpo = nome.strip()
    email_limpo = email.strip()

    if not nome_limpo:
        erros.append("Nome obrigatório não preenchido.")

    if not isinstance(idade, int) or isinstance(idade, bool) or idade < 0:
        erros.append("Idade deve ser um número inteiro maior ou igual a 0.")

    if not email_limpo or "@" not in email_limpo or email_limpo.startswith("@") or email_limpo.endswith("@"):
        erros.append("E-mail inválido (deve conter '@' em posição válida).")

    return {
        "valido": len(erros) == 0,
        "erros": erros,
        "dados": {"nome": nome_limpo, "idade": idade, "email": email_limpo},
    }


def executar_interativo() -> None:
    nome = input("Nome: ")
    idade_str = input("Idade: ").strip()
    email = input("E-mail: ")

    try:
        idade = int(idade_str)
    except ValueError:
        print("Resultado: INVÁLIDO -> A idade deve ser um número inteiro.")
        return

    resultado = validar_cadastro(nome, idade, email)
    if resultado["valido"]:
        print("Resultado: VÁLIDO ->", resultado["dados"])
    else:
        print("Resultado: INVÁLIDO ->", "; ".join(resultado["erros"]))


def executar_testes() -> None:
    casos = [
        ("Válida", ("Leonardo Gomes", 27, "leonardo@exemplo.com")),
        ("Fronteira (idade = 0)", ("Bebê", 0, "a@b.c")),
        ("Fronteira (espaços ao redor)", ("  Maria Silva  ", 18, "  maria@teste.com  ")),
        ("Inválida (nome vazio/espaços)", ("   ", 25, "user@teste.com")),
        ("Inválida (idade negativa)", ("João", -1, "joao@teste.com")),
        ("Inválida (e-mail sem @)", ("João", 20, "joaoteste.com")),
        ("Inválida (e-mail vazio)", ("João", 20, "   ")),
    ]

    print("=== Testes Exercício 01 (Validador de Cadastro) ===")
    for rotulo, (n, i, e) in casos:
        res = validar_cadastro(n, i, e)
        status = "VÁLIDO" if res["valido"] else f"INVÁLIDO ({res['erros']})"
        print(f"[{rotulo}] entrada=({n!r}, {i!r}, {e!r}) -> {status}")


if __name__ == "__main__":
    if "--test" in sys.argv:
        executar_testes()
    else:
        executar_interativo()