
# E-commerce Analytics Dashboard

## Sobre o projeto

Dashboard interativo desenvolvido em Python para análise exploratória de dados de e-commerce.

O projeto foi desenvolvido como parte do curso de Análise de Dados da EBAC (Escola Britânica de Artes Criativas e Tecnologia), com o objetivo de transformar dados em visualizações interativas e facilitar a interpretação das informações.

## Dashboard online

[Acesse o dashboard interativo](https://ecommerce-analytics-dashboard-8iia.onrender.com)

> O primeiro acesso pode demorar alguns instantes devido à hospedagem gratuita no Render.

## Tecnologias utilizadas

- Python
- Pandas
- Plotly
- Dash
- Statsmodels
- Visual Studio Code
- Git e GitHub

## Base de dados

O projeto utiliza o arquivo `ecommerce_estatistica.csv`, contendo 295 registros e 24 colunas na base original, com informações sobre produtos, marcas, preços, avaliações, descontos e vendas.

## Funcionalidades

- Dashboard interativo e responsivo.
- Filtros dinâmicos por marca e gênero.
- Atualização automática dos indicadores e gráficos.
- Análise exploratória de dados.
- Tratamento de filtros sem resultados.
- Interface web para visualização das informações.

## Indicadores de desempenho (KPIs)

| Indicador | Resultado |
|---|---:|
| Total de produtos | 295 |
| Preço médio | R$ 130,84 |
| Nota média | 4,48 / 5 |
| Desconto médio | 16,01% |

## Preview do Dashboard

![Dashboard E-commerce](dashboard.png)

## Visualizações

O dashboard apresenta sete gráficos interativos:

1. Histograma de distribuição dos preços.
2. Gráfico de distribuição dos produtos por gênero.
3. Ranking das 10 marcas com mais produtos.
4. Gráfico de dispersão entre preço e avaliação.
5. Mapa de calor de correlação.
6. Gráfico de densidade de preços e avaliações.
7. Gráfico de regressão linear entre avaliações e vendas codificadas.

## Principais insights

- A faixa de preços entre R$ 60 e R$ 80 apresenta a maior concentração de produtos.
- A marca Lupo possui a maior quantidade de registros, com 40 produtos.
- As categorias masculina e feminina representam aproximadamente 82,3% dos produtos.
- Existe uma forte correlação positiva de 0,91 entre o número de avaliações e as vendas codificadas.
- A correlação entre preço e nota é de aproximadamente 0,01, indicando uma relação linear praticamente inexistente.
- A maior concentração de avaliações está entre as notas 4 e 5.

A correlação entre variáveis não implica necessariamente causalidade.

## Estrutura do projeto

    ecommerce-dashboard/
    ├── app.py
    ├── ecommerce_estatistica.csv
    ├── requirements.txt
    ├── README.md
    └── .gitignore

## Como executar o projeto

### 1. Criar o ambiente virtual

    python -m venv .venv

### 2. Ativar o ambiente virtual no Windows

    .\.venv\Scripts\Activate.ps1

### 3. Instalar as dependências

    pip install -r requirements.txt

### 4. Executar a aplicação

    python app.py

### 5. Acessar o dashboard

Abra o navegador e acesse:

http://127.0.0.1:8050/

## Aprendizados

Durante o desenvolvimento deste projeto, foram aplicados conhecimentos de:

- Manipulação e tratamento de dados com Pandas.
- Análise exploratória de dados (EDA).
- Estatística descritiva.
- Correlação e regressão linear.
- Visualização interativa com Plotly.
- Desenvolvimento de aplicações web com Dash.
- Criação de indicadores de desempenho.
- Organização e versionamento de projetos.

## Autor

João Paulo Santos

Estudante de Análise de Dados | Python | SQL | Power BI

Projeto acadêmico desenvolvido para a EBAC.
