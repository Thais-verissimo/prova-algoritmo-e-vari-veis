def formatar_real(valor):
    return f"R${valor:,.2f}".replace(',', 'v').replace('.', ',').replace('v', '.')

tempo_servico = int(input("Digite o tempo de serviço (em anos): "))

entrada_fgts = input("Digite o valor do FGTS: R$ ")
entrada_fgts = entrada_fgts.replace('.', '').replace(',', '.')

valor_fgts = float(entrada_fgts)


if tempo_servico > 1:
    multa = valor_fgts * 0.40
    print(f"A multa será de {formatar_real(multa)} (40% do FGTS)")

else:
    print("Não há multa rescisória.")