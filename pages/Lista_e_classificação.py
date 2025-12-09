import streamlit as st
import pandas as pd
#----------PÁGINA 03----------
if "tarefas" not in st.session_state:
    st.session_state.tarefas = pd.DataFrame({
        "Tarefa": [],
        "Responsável": [],
        "Status": [],
        "Pontos": []
    })
st.title("🏡 Controle de Tarefas Domésticas")
st.write("Gerencie tarefas, atribua responsáveis e acompanhe o ranking!")
st.subheader("➕ Adicionar Tarefa")
tarefa = st.text_input("Descrição da tarefa:")
responsavel = st.text_input("Responsável:")
pontos = st.number_input("Pontos da tarefa:", min_value=1, max_value=1000, value=10)
if st.button("Adicionar"):
    if tarefa and responsavel:
        nova_linha = pd.DataFrame({
            "Tarefa": [tarefa],
            "Responsável": [responsavel],
            "Status": ["Pendente"],
            "Pontos": [pontos]
        })
        st.session_state.tarefas = pd.concat(
            [st.session_state.tarefas, nova_linha], ignore_index=True
        )
        st.success("Tarefa adicionada!")
    else:
        st.error("Preencha todos os campos!")
st.subheader("📋 Lista de Tarefas")
st.dataframe(st.session_state.tarefas, use_container_width=True)
st.subheader("📝 Listagem de Tarefas")
if st.session_state.tarefas.empty:
    st.info("Nenhuma tarefa cadastrada.")
else:
    for i, row in st.session_state.tarefas.iterrows():
        st.write(
            f"{i + 1}➡ **{row['Tarefa']}** — "
            f"Responsável: **{row['Responsável']}**, "
            f"Status: **{row['Status']}**, "
            f"Pontos: **{row['Pontos']}**"
        )
st.subheader("✔ Finalizar Tarefa")
tarefas_pendentes = st.session_state.tarefas[
    st.session_state.tarefas["Status"] == "Pendente"
]
if not tarefas_pendentes.empty:
    opcoes_formatadas = (
        tarefas_pendentes["Tarefa"] +
        " (" + tarefas_pendentes["Responsável"] + ")"
    ).tolist()
    tarefa_selecionada_formatada = st.selectbox(
        "Selecione uma tarefa:",
        opcoes_formatadas
    )
    tarefa_original = tarefa_selecionada_formatada.split(" (")[0]
    if st.button("Marcar como concluída"):
        idx_to_update = st.session_state.tarefas[
            (st.session_state.tarefas["Tarefa"] == tarefa_original) &
            (st.session_state.tarefas["Status"] == "Pendente")
        ].index
        if not idx_to_update.empty:
            st.session_state.tarefas.at[idx_to_update[0], "Status"] = "Concluída"
            st.success(f"Tarefa '{tarefa_original}' concluída!")
        else:
            st.error("Erro ao encontrar a tarefa.")
else:
    st.info("Nenhuma tarefa pendente.")
st.subheader("🏆 Ranking de Responsáveis")
df_concluidas = st.session_state.tarefas[
    st.session_state.tarefas["Status"] == "Concluída"
]
if df_concluidas.empty:
    st.info("Nenhuma tarefa concluída ainda.")
else:
    ranking = df_concluidas.groupby("Responsável")["Pontos"].sum().sort_values(ascending=False)
    st.bar_chart(ranking)
    st.write("### Ranking detalhado")
    st.table(ranking)
if st.button("Voltar para introdução"):
    st.switch_page("pages/Introdução.py")