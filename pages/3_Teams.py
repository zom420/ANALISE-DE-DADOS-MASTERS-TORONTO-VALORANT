import streamlit as st

st.set_page_config(
    page_title="Teams Stats",
    page_icon="📊",
    layout="wide"
)


# --- Importando dataframe da HOME --- #
df_data = st.session_state["data"]

# --- Filtrando Times --- #
times = df_data["team"].value_counts().index
team = st.sidebar.selectbox("Times", times)

st.title(team.upper())

# --- Planilha na Tela --- #
df_filtered = df_data[df_data["team"] == team].set_index('player_name')
df_filtered