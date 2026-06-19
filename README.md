![](img/printHome.png)

# 🌤️ Assistente de Viagem & Mala Inteligente

Este projeto é um agente de inteligência artificial de tarefa única focado em análise climática e planejamento de viagens. Ele consome dados em tempo real da API do OpenWeatherMap e utiliza o modelo **Gemini 2.5 Flash** para interpretar as informações e sugerir recomendações personalizadas de vestuário e atividades para o usuário.

Projeto desenvolvido como prática de estudos em IA, automação e desenvolvimento de agentes.

---

## 🚀 Tecnologias Utilizadas

* **Python 3.10+** (Ambiente de desenvolvimento)
* **Agno (Phidata):** Framework para orquestração e gerenciamento do agente.
* **Google Gemini API (SDK `google-genai`):** O "cérebro" do agente.
* **Streamlit:** Interface gráfica web simples e intuitiva.
* **OpenWeatherMap API:** Fonte de dados climáticos em tempo real.
* **DuckDuckGo Search Tools (Agno):** Para buscas complementares na internet.

---

## 📦 Estrutura do Projeto

```text
meu-projeto-agente/
│
├── .streamlit/
│   └── config.toml      # Configurações visuais do Streamlit (Dark Mode)
│
├── .env                 # Variáveis de ambiente e chaves de API (Ignorado no Git)
├── app.py               # Código principal do aplicativo
├── requirements.txt     # Dependências do projeto
└── README.md            # Documentação do projeto
```

## 🛠️ Como Configurar e Rodar o Projeto
Siga os passos abaixo para replicar o ambiente em qualquer computador:

1. Clonar ou Baixar o Projeto
Abra a pasta do projeto no seu terminal ou diretamente no PyCharm.

2. Configurar o Arquivo de Credenciais (.env)
Crie um arquivo chamado .env na raiz do projeto e adicione as suas chaves de API obtidas no Google AI Studio e no OpenWeatherMap:

```text
GEMINI_API_KEY=sua_chave_do_google_ai_studio_aqui
OPENWEATHER_API_KEY=sua_chave_do_openweather_aqui
```

## 3. Instalar as Dependências
Com o ambiente virtual (venv) ativo no seu terminal do PyCharm, instale todas as bibliotecas necessárias rodando:

```text
pip install -r requirements.txt
```

## 4. Executar a Aplicação
Para rodar a interface do Streamlit, execute o seguinte comando no terminal:

```text
streamlit run app.py
```

O seu navegador padrão abrirá automaticamente o endereço http://localhost:8501.

## 💡 Aprendizados Adquiridos neste Projeto
* Configuração e manipulação de ambientes virtuais em Python.

* Conexão e consumo de APIs REST utilizando a biblioteca requests.

* Conceito de Function Calling (Chamada de Função), permitindo que um LLM acione código Python nativo de forma autônoma.

* Criação de interfaces web rápidas e validação de campos obrigatórios com Streamlit.

* Isolamento de credenciais seguras utilizando arquivos .env.