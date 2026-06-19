import streamlit as st
import os
import requests
from agno.agent import Agent
from agno.models.google import Gemini
from agno.tools.duckduckgo import DuckDuckGoTools

#Importa a função para ler o .env
from dotenv import load_dotenv

#Carrega as variáveis do arquivo .env para a memória
load_dotenv()

def get_clima(cidade: str) -> str:
    """Busca as informações climáticas atuais de uma cidade.

        Args:
            cidade (str): O nome da cidade (ex: 'Americana' ou 'Paris').
        Returns:
            str: Dados formatados do clima ou mensagem de erro.
        """

    api_key = os.environ.get("OPENWEATHER_API_KEY", "GEMINI_API_KEY")
    url = f"https://api.openweathermap.org/data/2.5/weather?q={cidade}&appid={api_key}&units=metric&lang=pt_br"

    try:

        response = requests.get(url)
        if response.status_code == 200:
            dados = response.json()

            temp = dados['main']['temp']
            wind = dados['wind']['speed']
            descricao = dados['weather'][0]['description']
            return f"Cidade: {cidade} | Temperatura: {temp}°C | Condição: {descricao} | Vento: {wind} m/s"

        return f"Não foi possível encontrar a cidade '{cidade}'."

    except Exception as e:
       return f"Erro de conexão: {str(e)}"

#STREAMLIT
st.set_page_config(page_title="Agente de Clima Inteligente", page_icon="🌤️")
st.title("🌤️ Assistente de Viagem & Mala Inteligente")
st.subheader("Estudo prático com Agno, Gemini e Streamlit")

# Inputs na barra lateral ou tela principal
cidade_input = st.text_input("Para qual cidade você pretende ir?", placeholder="Ex: Americana, São Paulo")

if st.button("Analisar Destino"):
    if not cidade_input:
        st.warning("Por favor, digite o nome de uma cidade.")
    else:
        with st.spinner("O agente está consultando o clima e preparando as recomendações..."):

            # CRIAÇÃO DO AGENTE COM AGNO & GEMINI
            # O Agno facilita muito a criação de agentes passando funções diretas como ferramentas
            agente_clima = Agent(
                model=Gemini(id="gemini-2.5-flash"),
                tools=[get_clima, DuckDuckGoTools()],
                # ATIVA A MEMÓRIA: Mantém o histórico da conversa ativo neste objeto
                num_history_messages=True,
                # Opcional: limita quantas mensagens ele vai lembrar para não estourar o contexto
                num_history_sessions=5,
                markdown=True,
                instructions=[
                    "Você é um consultor de viagens especializado e focado em clima.",
                    "Sempre use a ferramenta 'get_clima' para obter os dados reais.",
                    "Após receber os dados do clima, faça uma análise inteligente:",
                    "1. Resuma brevemente como está o tempo lá.",
                    "2. Diga se é um bom dia para atividades ao ar livre ou se é melhor ficar em locais fechados.",
                    "3. Sugira 3 itens indispensáveis para o usuário colocar na mala com base na temperatura e condição "
                    "atual (ex: guarda-chuva, casaco pesado, protetor solar).",
                    "Seja amigável, direto e use formatação Markdown com emojis para a resposta ficar bonita."
                ],

            )

            # O Agno roda o loop de ferramentas automaticamente
            #agente_viagem_completo.print_response("Vou para São Paulo este fim de semana. Qual a previsão do tempo e tem algum show ou evento grande acontecendo por lá?")
            resposta_agente = agente_clima.run(f"Quero viajar para {cidade_input}. O que preciso saber?")

            # Exibe o resultado final formatado na tela do Streamlit
            st.markdown("---")
            st.markdown(resposta_agente.content)
