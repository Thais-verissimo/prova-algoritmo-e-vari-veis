def verificar_jornada():
    horas_trabalhadas = int(input("Digite o total de horas trabalhadas na semana: "))
    
    if horas_trabalhadas > 44:
        valor_hora_normal = float(input("Digite o valor da hora normal de trabalho: "))
        horas_extras = horas_trabalhadas - 44
        valor_hora_extra = valor_hora_normal * 1.5
        valor_total_extras = horas_extras * valor_hora_extra
        print(f"{horas_extras} horas extras a R$ {valor_hora_extra:.2f} cada.")
    else:
        print("Jornada de trabalho cumprida corretamente.")

verificar_jornada()  