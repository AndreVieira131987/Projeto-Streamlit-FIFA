import streamlit as st
import webbrowser
import pandas as pd
from datetime import datetime

if "data" not in st.session_state:
    df_data = pd.read_csv("datasets/CLEAN_FIFA23_official_data.csv", index_col=0)
    df_data = df_data[df_data["Contract Valid Until"] >= datetime.today().year]
    df_data = df_data[df_data["Value(£)"] > 0]
    df_data = df_data.sort_values(by="Overall", ascending=False)
    st.session_state["data"] = df_data

st.markdown("# FIFA 23 - Análise de Dados")

st.sidebar.markdown("Desenvolvido por [Andre Vieira](https://github.com/AndreVieira131987)")

btn = st.button("Acesse os dados no Kaggle")
if btn:
    webbrowser.open_new_tab("https://www.kaggle.com/datasets/bryanb/fifa-player-stats-database")

st.markdown("""
⚽ **Dashboard Interativo:** Evolução FIFA (17-23)

Bem-vindo ao portal de análise de dados da franquia FIFA! Este projeto transforma números brutos em insights visuais sobre a evolução do futebol virtual ao longo de sete edições.

---

### 📊 Sobre o Dataset
Este painel utiliza dados abrangentes que cobrem desde o **FIFA 17 até o FIFA 23**, permitindo uma análise histórica precisa.

* **Alcance:** Mais de 17.000 jogadores únicos catalogados.
* **Profundidade:** Mais de 60 colunas de dados, incluindo informações gerais, valores de mercado e todos os KPIs (*Key Performance Indicators*) técnicos que o jogo oferece.
* **Foco:** Desenvolvido tanto para a comunidade de Kagglers (cientistas de dados) quanto para Gamers e entusiastas do cenário de eSports, que cresce exponencialmente a cada ano.

---

### 🚀 O que você pode explorar aqui?
Neste projeto construído com **Python** e **Streamlit**, você tem controle total para filtrar e visualizar:

* **Análise Individual:** Compare estatísticas de jogadores específicos e veja como seus atributos evoluíram com o passar das temporadas.
* **Visão de Clubes e Seleções:** Identifique quais times possuem os elencos mais equilibrados e promissores.
* **Tendências de Mercado:** Entenda a flutuação de valor e potencial de crescimento de jovens promessas (*Wonderkids*).
""")

