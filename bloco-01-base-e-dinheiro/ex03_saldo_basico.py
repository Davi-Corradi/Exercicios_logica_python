def formatar_centavos(valor: int) -> str:
    sinal = "-" if valor < 0 else ""
    valor_absoluto = abs(valor)
    reais = valor_absoluto // 100
    centavos = valor_absoluto % 100
    reais_formatados = f"{reais:,}".replace(",", ".")
    return f"{sinal}R$ {reais_formatados},{centavos:02d}"

FORMATO_RECEITAS = ("receita", "r", "+")
FORMATO_DESPESAS = ("despesa", "d", "-")
total_receitas = 0
total_despesas = 0

while True:
    try:
        saldo_inicial = int(input("\nDigite o saldo inicial (em centavos): "))
        break
    except ValueError:
        print("Digite apenas números inteiros!")

for i in range(1, 4):
    while True:
        entrada = (
            input(f"\nEscolha a transação {i}/3 (receita/despesa): ")
            .strip()
            .lower()
        )

        if entrada in FORMATO_RECEITAS:
            tipo_padronizado = "receita"
            print("Tipo válido: receita (+)!")
            break

        elif entrada in FORMATO_DESPESAS:
            tipo_padronizado = "despesa"
            print("Tipo válido: despesa (-)!")
            break

        else:
            print("Formato inválido! Use: receita (r/+) ou despesa (d/-).\n")

    while True:
        try:
            valor = int(input("\nDigite o valor (em centavos): "))
            if valor <= 0:
                print("Valor inválido! Digite um valor positivo maior que zero.")
                continue
            break
        except ValueError:
            print("Tipo incorreto! Use apenas números inteiros.")

    if tipo_padronizado == "receita":
        total_receitas += valor
    else:
        total_despesas += valor

saldo_final = saldo_inicial + total_receitas - total_despesas

if saldo_final > 0:
    situacao = "Saldo Positivo!"
elif saldo_final < 0:
    situacao = "Saldo Negativo!"
else:
    situacao = "Saldo Zerado!"

print("\n ---- Resumo Financeiro ----")
print(f"Saldo Inicial: {formatar_centavos(saldo_inicial)}")
print(f"Total de Receitas: {formatar_centavos(total_receitas)}")
print(f"Total de Despesas: {formatar_centavos(total_despesas)}")
print(f"Saldo Final: {formatar_centavos(saldo_final)}")
print(f"Situação: {situacao}")