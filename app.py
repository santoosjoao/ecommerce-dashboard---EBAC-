
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from pathlib import Path
from dash import Dash, dcc, html, Input, Output

# ==========================================
# 1. LEITURA E TRATAMENTO DOS DADOS
# ==========================================

caminho = Path(__file__).parent / "ecommerce_estatistica.csv"

df = pd.read_csv(caminho)
df = df.drop(columns=["Unnamed: 0"], errors="ignore")

# ==========================================
# 2. CONFIGURAÇÃO DA APLICAÇÃO
# ==========================================

app = Dash(__name__)
app.title = "E-commerce Analytics"

server = app.server

CORES = [
    "#2563eb",
    "#0d9488",
    "#f59e0b",
    "#6366f1",
    "#ec4899",
    "#64748b",
    "#ef4444",
    "#8b5cf6",
    "#84cc16"
]

ESTILO_CARD = {
    "backgroundColor": "#ffffff",
    "padding": "20px",
    "borderRadius": "12px",
    "boxShadow": "0 2px 8px rgba(0,0,0,0.06)"
}

ESTILO_GRID = {
    "display": "grid",
    "gridTemplateColumns": "repeat(auto-fit, minmax(min(100%, 600px), 1fr))",
    "gap": "20px",
    "marginTop": "20px"
}

# ==========================================
# 3. FUNÇÕES AUXILIARES
# ==========================================

def criar_card(titulo, valor):
    return html.Div([
        html.P(
            titulo,
            style={
                "color": "#64748b",
                "margin": "0"
            }
        ),
        html.H2(
            valor,
            style={
                "color": "#0f172a",
                "marginBottom": "0"
            }
        )
    ], style=ESTILO_CARD)


def criar_container_grafico(id_grafico):
    return html.Div(
        dcc.Graph(
            id=id_grafico,
            config={"displaylogo": False}
        ),
        style=ESTILO_CARD
    )


def estilizar_grafico(figura):
    figura.update_layout(
        template="plotly_white",
        font_family="Arial",
        font_color="#334155",
        paper_bgcolor="#ffffff",
        plot_bgcolor="#ffffff",
        margin=dict(l=50, r=25, t=65, b=50),
        height=450,
        title_font_size=17,
        separators=",."
    )

    return figura


def formatar_numero(valor):
    return f"{valor:,.2f}".replace(
        ",", "X"
    ).replace(".", ",").replace("X", ".")


# ==========================================
# 4. LAYOUT DO DASHBOARD
# ==========================================

app.layout = html.Div([

    # Cabeçalho
    html.Div([
        html.H1(
            "E-commerce Analytics",
            style={"margin": "0"}
        ),
        html.P(
            "Dashboard de análise exploratória de dados",
            style={
                "color": "#cbd5e1",
                "marginBottom": "0"
            }
        )
    ], style={
        "backgroundColor": "#0f172a",
        "color": "#ffffff",
        "padding": "30px",
        "borderRadius": "12px"
    }),

    # Filtros
    html.Div([

        html.Div([
            html.Label("Filtrar por marca"),
            dcc.Dropdown(
                id="filtro-marca",
                options=[
                    {"label": marca, "value": marca}
                    for marca in sorted(df["Marca"].unique())
                ],
                multi=True,
                placeholder="Todas as marcas"
            )
        ]),

        html.Div([
            html.Label("Filtrar por gênero"),
            dcc.Dropdown(
                id="filtro-genero",
                options=[
                    {"label": genero, "value": genero}
                    for genero in sorted(df["Gênero"].unique())
                ],
                multi=True,
                placeholder="Todos os gêneros"
            )
        ])

    ], style=ESTILO_GRID),

    # Indicadores
    html.Div(
        id="indicadores",
        style={
            "display": "grid",
            "gridTemplateColumns": "repeat(auto-fit, minmax(200px, 1fr))",
            "gap": "20px",
            "marginTop": "20px"
        }
    ),

    # Gráficos
    html.Div([

        criar_container_grafico("histograma"),
        criar_container_grafico("pizza"),
        criar_container_grafico("barras"),
        criar_container_grafico("dispersao"),
        criar_container_grafico("mapa-calor"),
        criar_container_grafico("densidade"),
        criar_container_grafico("regressao")

    ], style=ESTILO_GRID),

    # Rodapé
    html.Footer(
        "Projeto de Análise de Dados | EBAC | Python, Plotly e Dash",
        style={
            "textAlign": "center",
            "color": "#64748b",
            "padding": "30px"
        }
    )

], style={
    "fontFamily": "Arial, sans-serif",
    "backgroundColor": "#f1f5f9",
    "padding": "25px",
    "minHeight": "100vh"
})


# ==========================================
# 5. CALLBACK PARA ATUALIZAÇÃO DOS GRÁFICOS
# ==========================================

@app.callback(
    Output("indicadores", "children"),
    Output("histograma", "figure"),
    Output("pizza", "figure"),
    Output("barras", "figure"),
    Output("dispersao", "figure"),
    Output("mapa-calor", "figure"),
    Output("densidade", "figure"),
    Output("regressao", "figure"),
    Input("filtro-marca", "value"),
    Input("filtro-genero", "value")
)
def atualizar_dashboard(marcas, generos):

    dados = df.copy()

    # Aplicação dos filtros
    if marcas:
        dados = dados[dados["Marca"].isin(marcas)]

    if generos:
        dados = dados[dados["Gênero"].isin(generos)]

    # Tratamento de filtros sem resultados
    if dados.empty:

        indicadores = [
            criar_card("Total de produtos", "0"),
            criar_card("Preço médio", "—"),
            criar_card("Nota média", "—"),
            criar_card("Desconto médio", "—")
        ]

        figura = go.Figure()

        figura.add_annotation(
            text="Nenhum produto encontrado",
            x=0.5,
            y=0.5,
            xref="paper",
            yref="paper",
            showarrow=False
        )

        figura.update_xaxes(visible=False)
        figura.update_yaxes(visible=False)

        return indicadores, *[
            estilizar_grafico(figura) for _ in range(7)
        ]

    # Indicadores de desempenho
    indicadores = [

        criar_card(
            "Total de produtos",
            len(dados)
        ),

        criar_card(
            "Preço médio",
            f'R$ {formatar_numero(dados["Preço"].mean())}'
        ),

        criar_card(
            "Nota média",
            f'{formatar_numero(dados["Nota"].mean())} / 5'
        ),

        criar_card(
            "Desconto médio",
            f'{formatar_numero(dados["Desconto"].mean())}%'
        )
    ]

    # 1. Histograma
    histograma = px.histogram(
        dados,
        x="Preço",
        nbins=20,
        title="Distribuição dos preços",
        color_discrete_sequence=CORES
    )

    histograma.update_yaxes(
        title="Quantidade de produtos"
    )

    # 2. Gráfico de pizza
    pizza = px.pie(
        dados,
        names="Gênero",
        hole=0.45,
        title="Distribuição por gênero",
        color_discrete_sequence=CORES
    )

    pizza.update_traces(
        textposition="inside",
        textinfo="percent"
    )

    pizza.update_layout(
        uniformtext_minsize=10,
        uniformtext_mode="hide"
    )

    # 3. Gráfico de barras
    top_marcas = (
        dados["Marca"]
        .value_counts()
        .head(10)
        .rename_axis("Marca")
        .reset_index(name="Quantidade")
    )

    barras = px.bar(
        top_marcas,
        x="Quantidade",
        y="Marca",
        orientation="h",
        text="Quantidade",
        title="Top 10 marcas por quantidade de produtos",
        color_discrete_sequence=CORES
    )

    barras.update_yaxes(
        categoryorder="total ascending"
    )

    # 4. Gráfico de dispersão
    dispersao = px.scatter(
        dados,
        x="Preço",
        y="Nota",
        color="Gênero",
        hover_name="Título",
        title="Relação entre preço e avaliação",
        color_discrete_sequence=CORES
    )

    dispersao.update_layout(
        legend=dict(
            orientation="h",
            yanchor="top",
            y=-0.2,
            xanchor="center",
            x=0.5
        ),
        margin=dict(b=120)
    )
    # 5. Mapa de correlação
    colunas = [
        "Preço",
        "Nota",
        "Desconto",
        "N_Avaliações",
        "Qtd_Vendidos_Cod"
    ]

    matriz = dados[colunas].corr()

    mapa_calor = px.imshow(
        matriz,
        text_auto=".2f",
        color_continuous_scale="RdBu_r",
        zmin=-1,
        zmax=1,
        aspect="auto",
        title="Mapa de correlação"
    )

    # 6. Gráfico de densidade
    densidade = px.density_contour(
        dados,
        x="Preço",
        y="Nota",
        title="Densidade de preços e avaliações",
        color_discrete_sequence=CORES
    )

    densidade.update_traces(
        contours_coloring="fill"
    )

    # 7. Gráfico de regressão
    usar_regressao = (
        len(dados) >= 3
        and dados["N_Avaliações"].nunique() > 1
        and dados["Qtd_Vendidos_Cod"].nunique() > 1
    )

    regressao = px.scatter(
        dados,
        x="N_Avaliações",
        y="Qtd_Vendidos_Cod",
        trendline="ols" if usar_regressao else None,
        trendline_color_override="#ef4444",
        title="Relação entre avaliações e vendas",
        color_discrete_sequence=CORES,
        labels={
            "N_Avaliações": "Número de avaliações",
            "Qtd_Vendidos_Cod": "Vendas codificadas"
        }
    )

    figuras = [
        histograma,
        pizza,
        barras,
        dispersao,
        mapa_calor,
        densidade,
        regressao
    ]

    return indicadores, *[
        estilizar_grafico(figura)
        for figura in figuras
    ]


# ==========================================
# 6. EXECUÇÃO DA APLICAÇÃO
# ==========================================

if __name__ == "__main__":
    app.run(debug=False)
