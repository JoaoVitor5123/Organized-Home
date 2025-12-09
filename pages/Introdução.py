import streamlit as st
#----------PÁGINA 02----------
st.title("🖐️ Olá, Sejá bem-vindo ao Organized Home!")
st.write("""Cuidar da casa nem sempre é fácil mas não precisa ser complicado. Aqui, você encontra uma forma simples, prática e inteligente de organizar todas as atividades domésticas em um só lugar.
Com nosso sistema, sua família ganha mais tempo, equilíbrio e tranquilidade, transformando as tarefas do lar em algo leve, compartilhado e bem distribuído.
Planeje, acompanhe e finalize tarefas com facilidade. De pequenos afazeres a grandes rotinas, tudo fica claro, organizado e ao alcance de todos.
Mais organização. Mais união. Mais tempo para o que realmente importa.
Comece agora e descubra como sua casa pode funcionar de maneira mais harmônica todos os dias.""")
st.title("🤔Como funciona?")
st.markdown("""
**Cadastro de tarefas:**
Você cria uma lista com todas as atividades de casa: lavar louça, arrumar os quartos, tirar o lixo, cuidar da casa, cuidar das plantas, ect.\n
**Definição de resposáveis:**
Cada tarefa pode ser atribuída a uma pessoa específica, seja um familiar, amigo ou colega de casa.\n
**Pontuação das tarefas concluídas:**  
Cada a tarefa tem uma pontuação diferente ou podem ser modificados pelo usuário\n
**Sistema de ranking:**
O ranking demostra quem realizou mais tarefas domésticas.\n
""")
st.title("✨Benefícios do Organized Home:")
st.markdown("""
* Organização clara da rotina doméstica
* Uma melhor divisão de deveres domésticos
* Uma melhor responsabilidades entres os moradores
* Competição amigável entre os moradores
* Acompanhamento fácilas tarefas domésticas 
* Redução de conflitos na casa """) 
st.title("📝Em resumo:")
st.write("""O Organized Home é um sistema simples para organizar as tarefas domésticas.
Nele, você cadastra tarefas, define responsáveis, acompanha pontuações e vê um ranking de quem mais contribuiu. 
O objetivo é tornar a rotina da casa mais clara, equilibrada e colaborativa, reduzindo conflitos e facilitando a divisão de responsabilidades.
""")
if st.button("Avançar para a lista"):
    st.switch_page("pages/Lista_e_classificação.py")