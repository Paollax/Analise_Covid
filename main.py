#Importar bibliotecas
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

#Configurar estilo dos gráficos
sns.set(style="whitegrid")

#Carregar os dados
url = "https://covid.ourworldindata.org/data/owid-covid-data.csv"
dados = pd.read_csv(url)

#Explorar os dados
print(dados.head())  #Ver as primeiras linhas
print(dados.info())  #Ver informações gerais
print(dados.isnull().sum())  #Checar valores ausentes

#Selecionar dados relevantes
#Filtrar Brasil, Estados Unidos e China
paises = dados[dados['location'].isin(['Brazil', 'United States', 'China'])]

#Selecionar apenas colunas importantes e limpar dados
paises = paises[['date', 'location', 'new_cases_per_million', 'new_deaths']].dropna()

#Converter datas para formato datetime
paises['date'] = pd.to_datetime(paises['date'])

#Separar os dados do Brasil para análise específica
brasil = dados[dados['location'] == 'Brazil']
brasil = brasil[['date', 'new_cases', 'new_deaths', 'people_vaccinated']].dropna()
brasil['date'] = pd.to_datetime(brasil['date'])

#Criar gráficos

#Evolução de novos casos por milhão (Brasil, EUA e China)
plt.figure(figsize=(12, 6))
sns.lineplot(data=paises, x='date', y='new_cases_per_million', hue='location')
plt.title('Novos Casos por Milhão (Brasil, EUA e China)')
plt.xlabel('Data')
plt.ylabel('Casos por Milhão')
plt.legend(title='País')
plt.show()

#Evolução das mortes no Brasil
plt.figure(figsize=(12, 6))
sns.lineplot(data=brasil, x='date', y='new_deaths', color='red', label='Novas Mortes')
plt.title('Evolução das Mortes por COVID-19 no Brasil')
plt.xlabel('Data')
plt.ylabel('Novas Mortes')
plt.legend()
plt.show()

#Evolução da vacinação no Brasil
plt.figure(figsize=(12, 6))
sns.lineplot(data=brasil, x='date', y='people_vaccinated', color='green', label='Pessoas Vacinadas')
plt.title('Evolução da Vacinação no Brasil')
plt.xlabel('Data')
plt.ylabel('Pessoas Vacinadas')
plt.legend()
plt.show()