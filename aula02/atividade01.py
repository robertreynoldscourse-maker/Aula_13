import pandas as pd

df_vendas_roupas = pd.read_excel('vendas_roupas.xlsx')
print(70*'=')
print('\nVisão Geral dos dados da planilha')
print(df_vendas_roupas.head(10))

print(70*'=')
print('\nQuantidade total de peças vendidas')
print(df_vendas_roupas['Unidades Vendidas'].sum())

print(70*'=')
print('\nMedia dos preços vendidos')
print(df_vendas_roupas['Preço por Unidade (R$)'].mean())

print(70*'=')
print('\nProduto com maior faturamento')
print(df_vendas_roupas.loc[df_vendas_roupas['Faturamento Total (R$)'].idxmax(), 'Produto'])
print(df_vendas_roupas['Faturamento Total (R$)'].max())

print(70*'=')
print('\nProduto com menor faturamento')
print(df_vendas_roupas.loc[df_vendas_roupas['Faturamento Total (R$)'].idxmin(), 'Produto'])
print(df_vendas_roupas['Faturamento Total (R$)'].min())

print(70*'=')
print('\nProdutos com nivel de satisfação baixo')
print(df_vendas_roupas[df_vendas_roupas['Satisfação'] == 'Baixo'])

print(70*'=')
print('\nProdutos com faturamento acima da média')
media = df_vendas_roupas['Faturamento Total (R$)'].mean()
print(f'A media é: {media}')
#print(df_vendas_roupas.loc[df_vendas_roupas['Faturamento Total (R$)'] >= media, ['Produto', 'Faturamento Total (R$)']])
print(df_vendas_roupas[df_vendas_roupas['Faturamento Total (R$)'] >= media])