FORMATO_ACEITO_RECEITA = ("receita", "r", "+")
FORMATO_ACEITO_DESPESA = ("despesa", "d", "-")
contador_receita = 0
contador_despesa = 0


while True:
    entrada = (
        input("\nEscolha a transação (receita/despesa ou digite 0 para sair): ")
        .strip()
        .lower()
    )

    if entrada in FORMATO_ACEITO_RECEITA:
        print("Tipo válido: receita (+)!")
        contador_receita += 1

    elif entrada in FORMATO_ACEITO_DESPESA:
        print("Tipo válido: despesa (-)!")
        contador_despesa += 1

    elif entrada == "0":
        print("\nPrograma Encerrado...")
        break

    else:
        print("Tipo Inválido! Use: receita (r/+), despesa (d/-) ou 0 para sair.")
        continue

    while True:
        continua = input("Deseja continuar (S/N)? ").strip().upper()

        if continua in ("S", "N"):
            break

        else:
            print("Opção Inválida! Digite apenas 'S' ou 'N'")

    if continua == "N":
        print("\nPrograma Encerrado...")
        break
    
print(f"Quantidade de Receitas: {contador_receita}")
print(f"Quantidade de Despesas: {contador_despesa}")