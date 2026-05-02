# 🍕 Previsão de Preço de Pizzas - Machine Learning

Este projeto utiliza um modelo de **Regressão Linear** para prever o preço de uma pizza com base no seu diâmetro. É uma aplicação prática de Inteligência Artificial com interface web interativa.

## 🚀 Tecnologias Utilizadas
- **Python**: Linguagem principal.
- **Scikit-Learn**: Biblioteca para criação do modelo de Machine Learning.
- **Streamlit**: Framework para a criação da interface web.
- **Pandas**: Manipulação dos dados (pizzas.csv).
- **UV**: Gerenciamento moderno de pacotes e ambientes virtuais.

## 📊 Como o modelo funciona
O modelo foi treinado utilizando um conjunto de dados simples contendo diâmetros e preços. Através da Regressão Linear, ele consegue realizar **interpolações** (prever valores não exatos que estão na média dos dados) para sugerir preços coerentes.

## 🛠️ Como rodar o projeto
Para executar este projeto localmente, você precisará ter o **uv** instalado.

1. Clone o repositório:
  bash
  git clone https://github.com/ArthurGuimara/previsao-preco-pizzas.git

   Instale as dependências e rode o app:

2- Instale as dependências e rode o app:
  streamlit run app.py
