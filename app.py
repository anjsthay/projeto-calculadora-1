import streamlit as st
import calculadora as calc

st.image("https://cdn-blog.superprof.com/blog_br/wp-content/uploads/2016/11/como-calcular-rapidamente.jpg", width=700)
st.title("Calculadora 🐯")
st.subheader("calculadora de soma, subtração, multiplicação e divisão") 

n1 = st.number_input("Digite o primeiro número:")
n2 = st.number_input("Digite o segundo número:")

operacao = st.selectbox("Selecione a operação:", ["+", "-", "*", "/"])
if st.button("Calcular"):
    resultado = calc.calcular(n1, n2, operacao)
    st.write(f"O resultado de {n1} {operacao} {n2} é: {resultado}")










    

