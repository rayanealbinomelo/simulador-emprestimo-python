valor_casa = float(input('Digite o valor do imóvel: R$ '))
salario_comprador = float(input('Digite o salário do comprador: R$ '))
tempo_pagamento = int(input('Em quantos anos deseja pagar? '))

prestacao = valor_casa / (tempo_pagamento * 12)

limite_aprovado = salario_comprador * 0.30
limite_analise = salario_comprador * 0.40

print('\n--- Resultado da simulação ---')
print('Valor do imóvel: R$ {:.2f}'.format(valor_casa))
print('Salário do comprador: R$ {:.2f}'.format(salario_comprador))
print('Prestação mensal: R$ {:.2f}'.format(prestacao))

if prestacao <= limite_aprovado:
    print('Status: Empréstimo APROVADO!')
elif prestacao <= limite_analise:
    print('Status: Empréstimo em ANÁLISE.')
else:
    print('Status: Empréstimo NEGADO.')