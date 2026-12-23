numeros_inteiros = [15050, 5, 0, -4205, 150025000, 1000000, 100500, 2300115432134]
numeros_formatados = []

for numero in numeros_inteiros:
    sinal = ""

    if numero < 0:
        sinal = "-"
        numero = abs(numero)

    reais = numero // 100
    centavos = numero % 100
    
    # partes_milhar = []

    # while reais >= 1000:
    #     milhar = reais % 1000
    #     partes_milhar.append(f"{milhar:03d}")
    #     reais = reais // 1000

    # partes_milhar.append(str(reais))
    # partes_milhar.reverse()
    # reais_formatados = ".".join(partes_milhar)
    
    reais_formatados = f"{reais:,}".replace(",", ".")
    valor_sem_sinal = f"{reais_formatados},{centavos:02d}"

    valor_final = f"{sinal}R$ {valor_sem_sinal}"
    numeros_formatados.append(valor_final)

    print(f"Numeros formatados: {sinal:>1}R$ {valor_sem_sinal}")

print(f"\nFormatacao por lista:", numeros_formatados)