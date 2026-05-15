import pandas as pd 

#pip install openpyxl ----P/ ler planilhas do Excel
df_eletricos = pd.read_excel('vendas_eletronicos.xlsx')
print(df_eletricos.head(10))


print(df_eletricos['Produto'])

print('\nMaior valor do Faturamento')
print(45*'=')
print(df_eletricos.loc[df_eletricos['Faturamento Total (R$)'].idxmax(), 'Produto'])
print(df_eletricos['Faturamento Total (R$)'].max())

print('\nMenor valor do Faturamento')
print(45*'=')
print(df_eletricos.loc[df_eletricos['Faturamento Total (R$)'].idxmin(), 'Produto'])
print(df_eletricos['Faturamento Total (R$)'].min())

print('\nValor Total do Faturamento')
print(45*'=')
print(df_eletricos['Faturamento Total (R$)'].sum())

print('\nTotal de Unidades Vendidas')
print(45*'=')
print(df_eletricos['Unidades Vendidas'].sum())

print('\nMedia dos Produtos')
print(45*'=')
print(df_eletricos['Preco por Unidade (R$)'].mean())

print('\nProdutos Acima da Media')
print(45*'=')
media = df_eletricos['Preco por Unidade (R$)'].mean()
print(df_eletricos[df_eletricos['Faturamento Total (R$)'] >= media])

print('\nMostrando a linha inteira sem especificar só o "produto", senão toda a informação do maior Faturamento ')
print(45*'=')
print(df_eletricos.loc[df_eletricos['Faturamento Total (R$)'].idxmax()]) 