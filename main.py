"""Assistente financeiro com IA - projeto de portfólio de Jeferson Macauba.

Um assistente em Python que conversa com o usuário e ajuda a:
- montar um orçamento simples (regra 50/30/20);
- calcular quanto guardar por mês para atingir uma meta;
- simular juros compostos de um investimento.

Nesta primeira versão, as respostas são geradas por regras e cálculos
em Python. O próximo passo do projeto é conectar uma IA de verdade
(como a API do Gemini) para responder perguntas livres.
"""


def formatar_reais(valor):
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def orcamento(renda_mensal):
    necessidades = renda_mensal * 0.50
    desejos = renda_mensal * 0.30
    guardar = renda_mensal * 0.20
    return (
        f"Com renda de {formatar_reais(renda_mensal)}, a regra 50/30/20 sugere:\n"
        f"- Necessidades (moradia, comida, contas): {formatar_reais(necessidades)}\n"
        f"- Desejos (lazer, compras): {formatar_reais(desejos)}\n"
        f"- Guardar e investir: {formatar_reais(guardar)}"
    )


def meta(valor_da_meta, meses):
    por_mes = valor_da_meta / meses
    return (
        f"Para juntar {formatar_reais(valor_da_meta)} em {meses} meses, "
        f"você precisa guardar {formatar_reais(por_mes)} por mês."
    )


def juros_compostos(valor_inicial, aporte_mensal, taxa_mensal, meses):
    saldo = valor_inicial
    for _ in range(meses):
        saldo = saldo * (1 + taxa_mensal / 100) + aporte_mensal
    investido = valor_inicial + aporte_mensal * meses
    return (
        f"Investindo {formatar_reais(valor_inicial)} e guardando "
        f"{formatar_reais(aporte_mensal)} por mês, a {taxa_mensal}% ao mês, "
        f"em {meses} meses você terá {formatar_reais(saldo)} "
        f"(investiu {formatar_reais(investido)} e ganhou "
        f"{formatar_reais(saldo - investido)} de juros)."
    )


def responder(pergunta):
    texto = pergunta.lower()
    if "orçamento" in texto or "orcamento" in texto or "renda" in texto:
        return "Me diga sua renda mensal que eu monto seu orçamento 50/30/20. Exemplo: renda 3000"
    if "meta" in texto or "juntar" in texto or "guardar" in texto:
        return "Me diga a meta e o prazo. Exemplo: meta 10000 em 12 meses"
    if "juros" in texto or "invest" in texto or "render" in texto:
        return "Me diga valor inicial, aporte mensal, taxa e meses. Exemplo: investir 1000, guardar 200 por mês, 1% ao mês, 12 meses"
    if "oi" in texto or "olá" in texto or "ola" in texto:
        return "Olá! Eu sou seu assistente financeiro. Posso ajudar com orçamento, meta para guardar dinheiro e simulação de juros."
    return "Ainda estou aprendendo. Tente perguntar sobre orçamento, meta ou juros."


def main():
    print("Assistente Financeiro com IA")
    print("Pergunte sobre orçamento, meta ou juros. Digite 'sair' para terminar.\n")
    while True:
        pergunta = input("Você: ").strip()
        if pergunta.lower() in ("sair", "exit", "quit"):
            print("Assistente: Até logo! Continue guardando dinheiro.")
            break
        print("Assistente:", responder(pergunta), "\n")


if __name__ == "__main__":
    main()
