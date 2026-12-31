def texto_para_centavos(valor: int) -> str:
    sinal = "-" if valor < 0 else ""
    valor_absoluto = abs(valor)
    reais = valor_absoluto // 100
    centavos = valor_absoluto % 100
    return 0

input("Digite a quantia para conversão: ")