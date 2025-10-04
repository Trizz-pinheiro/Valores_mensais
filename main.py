import matplotlib.pyplot as plt

valores_mensais = {}

print('Digite o mês e o valor feito no mês. Digite fim para terminar')

while True:
  mes = input('Digite o mês: ')
  if mes == 'fim':
    break
  try:
    valor = int(input(f'Digite o valor feito no mês de {mes}: '))
  except ValueError:
    print('Preço inválido. Tente novamente.')
    continue

  valores_mensais[mes] = valor

meses = list(valores_mensais.keys())
lucros = list(valores_mensais.values())

plt.figure(figsize=(10, 6))
plt.bar(meses, lucros, color='royalblue')

plt.xlabel('Mês', fontsize=12)
plt.ylabel('Valores (lucro mensal)')
plt.title('Lucro mensal por Periodo', fontsize=14, fontweight='bold')


plt.show()
