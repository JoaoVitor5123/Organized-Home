import streamlit as st
#----------PÁGINA 01----------
st.title("🔐Login e Cadastro")
st.subheader("Para avançar no site é necessário realizar o login")
if "usuarios" not in st.session_state:
    st.session_state.usuarios = {}
menu = st.selectbox("Menu", ["Login", "Cadastro"])
if menu == "Login":
    usuario = st.text_input("Usuário")
    senha = st.text_input("Senha", type="password")
    if st.button("Entrar"):
        if usuario in st.session_state.usuarios and st.session_state.usuarios[usuario] == senha:
            st.switch_page("pages/Introdução.py")
        else:
            st.error("Usuário ou senha incorretos.")
elif menu == "Cadastro":
    novo = st.text_input("Novo usuário")
    nova_senha = st.text_input("Senha", type="password")
    if st.button("Cadastrar"):
        if novo in st.session_state.usuarios:
            st.error("Usuário já existe.")
        else:
            st.session_state.usuarios[novo] = nova_senha
            st.success("Usuário cadastrado!")