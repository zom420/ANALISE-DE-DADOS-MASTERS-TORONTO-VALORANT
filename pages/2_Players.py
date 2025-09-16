import streamlit as st
import ast

st.set_page_config(
    page_title="Players Stats",
    page_icon="📊",
    layout="wide"
)



# --- Importando dataframe da home --- #
df_data = st.session_state["data"]


# --- Filtrando Jogadores Pelo Time --- #
times = df_data["team"].value_counts().index
team = st.sidebar.selectbox("Times", times)

df_players = df_data[df_data["team"] == team]
players = df_players["player_name"].value_counts().index
player = st.sidebar.selectbox("Jogador", players)

player_stats = df_data[df_data["player_name"] == player].iloc[0]


# --- Criando Status na tela de acordo com o jogador --- #
st.title(f"{player_stats['player_name'].upper()}")
st.markdown(f"""**Clube:** {player_stats['team']}""")

# Transformando os agentes de string para lista para conseguir mostrar na tela de maneira organizada
agents = ast.literal_eval(player_stats["agents"])
st.markdown(f"""**Agentes:** {', '.join(agents)}""")

# --- Criando as Colunas dos Stats dos Jogadores --- #
col1, col2, col3, col4 = st.columns(4)

col1.markdown((f"""**ROUNDS JOGADOS:** {player_stats['rounds']}"""))
col2.markdown((f"""**RATING:** {player_stats['rating']}"""))
col3.markdown((f"""**ACS:** {player_stats['acs']}"""))

st.subheader(f"Kast {player_stats['kast'].replace("%","")}")
st.progress(int(player_stats['kast'].replace("%","")))

col1, col2, col3 = st.columns(3)
col1.metric(
    label = 'K/D ratio',
    value = player_stats['kd_ratio'],
    border = True,
    delta = f'{player_stats['kd_ratio'] - 1:.2f}'
    )

col2.metric(
    label = 'Kast',
    value = player_stats['adr'],
    border = True,
    delta = f'{player_stats['adr'] - 150:.2f}'
    )

col3.metric(
    label = 'Taxa de HS',
    value = player_stats['hs_percent'],
    border = True,
    delta = f'{int(player_stats['hs_percent'].replace('%','')) - 29}%'
    )
