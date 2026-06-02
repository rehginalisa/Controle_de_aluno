import pandas as pd

# 1. Criar um dicionário com dados
dados = {'Nome': ['Ana', 'Bruno', 'Carlos', 'Diana'],
         'Idade': [23, 35, 45, 29],
         'Cidade': ['São Paulo', 'Rio', 'Curitiba', 'Salvador']}

# 2. Transformar em DataFrame
df = pd.DataFrame(dados)

# 3. Exibir o DataFrame
print(df)

# 4. Filtrar pessoas com idade maior que 30
print(df[df['Idade'] > 30])

