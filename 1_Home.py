import streamlit as st
import pandas as pd
import webbrowser

st.set_page_config(
    page_title="Masters Toronto",
    page_icon="🖥️",
    layout="wide"
)


# --- Lendo data Frame --- #
if "data" not in st.session_state:
    df_data = pd.read_csv("player_stats.csv", index_col=0)
    st.session_state["data"] = df_data

# --- Introdução da página --- #

st.title('Player Stats Masters Valorant Toronto')
st.sidebar.markdown('Desenvolvido por [Lucas Penedo](https://www.linkedin.com/in/lucas-penedo-0b55b5215/)')
btn = st.button("Acesse os dados no Kaggle")
if btn:
    webbrowser.open_new_tab('https://www.kaggle.com/datasets/piyush86kumar/valorant-masters-toronto-2025')

st.markdown("""
🚀 Dashboard Interativo com Streamlit: Análise de Estatísticas do Masters Valorant Toronto 2025 🎮📊

💡 O que a aplicação oferece:
Página inicial com introdução ao projeto e link direto para o dataset no Kaggle.
Visualização por jogador com métricas como: rounds jogados, rating, KAST, K/D ratio, HS%, entre outros.
Visualização por equipe, permitindo comparar o desempenho dos jogadores lado a lado dentro de cada time.

🛠️ Tecnologias utilizadas:
Python
Streamlit
Pandas
Webbrowser (para abrir links diretamente da aplicação)
Os dados foram tratados e estruturados em um arquivo .csv, garantindo uma experiência fluida e interativa para quem deseja explorar o desempenho dos players no campeonato.
""")
