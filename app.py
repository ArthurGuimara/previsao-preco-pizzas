import streamlit as st
import pandas as pd
from sklearn.linear_model import LinearRegression

df = pd.read_csv('pizzas.csv')

modelo = LinearRegression()
x = df[['diametro']]
y = df[['preco']]

modelo.fit(x, y)

st.title("Previsão de Preço de Pizza")
st.divider()

diametro = st.number_input("Digite o diâmetro da pizza em cm: ")

if diametro:
    preco_previsto = modelo.predict([[diametro]])[0][0]
    st.write(f"O preço previsto para uma pizza com o diâmetro de {diametro} cm é de R$ {preco_previsto:.2f}")
