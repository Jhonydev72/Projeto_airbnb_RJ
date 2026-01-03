📌 Sobre o Projeto
Este é um projeto completo de Ciência de Dados que tem como objetivo prever os preços de diária de imóveis para alugar no Airbnb da cidade do Rio de Janeiro. O foco está em imóveis mais acessíveis, com preços de até R$ 1.200,00 por diária, tornando a análise especialmente útil para viajantes com orçamento limitado.

🎯 Objetivos
🔍 Análise Exploratória: Entender o mercado de aluguel por diária no Rio

🤖 Modelo Preditivo: Criar um modelo de Machine Learning para prever preços

🚀 Deploy: Disponibilizar o modelo através de uma aplicação web interativa

💡 Insights: Identificar os fatores que mais influenciam o preço das diárias

📊 Análise de Dados

📈 Dataset
O projeto utiliza dados reais do Airbnb do Rio de Janeiro, incluindo:

Localização: Latitude e longitude dos imóveis

Características: Número de quartos, banheiros, camas, etc.

Comodidades: Lista de amenities oferecidas

Avaliações: Notas e reviews dos hóspedes

Regras: Políticas de cancelamento, noites mínimas, etc.

📥 Instalação Passo a Passo
1. Clone o Repositório
bash
git clone https://github.com/Jhonydev72/Projeto_airbnb_RJ.git
cd airbnb-rio-prediction
2. Crie e Ative o Ambiente Virtual (venv)
Windows:

bash
# Criar ambiente virtual
python -m venv venv

# Ativar
venv\Scripts\activate
Linux/Mac:

bash
# Criar ambiente virtual
python3 -m venv venv

# Ativar
source venv/bin/activate
3. Instale as Dependências
bash
pip install --upgrade pip
pip install -r requirements.txt
4. Execute a Aplicação
bash
streamlit run deploy.py

🎮 Como Usar a Aplicação
Interface Principal
A aplicação possui uma interface amigável dividida em duas seções:

📊 Barra Lateral (Inputs)
Localização: Latitude e longitude do imóvel

Capacidade: Número de hóspedes, quartos, banheiros e camas

Características: Tipo de propriedade, tipo de quarto, política de cancelamento

Regras: Noites mínimas, taxa para pessoas extras

Status do Anfitrião: Se é Superhost e se permite reserva instantânea

🎯 Área Principal
Título: Descrição do projeto

Botão de Previsão: Gera a estimativa de preço

Resultado: Exibe o valor previsto em formato visual

Detalhes: Opção para ver os dados enviados ao modelo

Passo a Passo para Fazer uma Previsão
Preencha os dados na barra lateral:

Insira a localização aproximada (use coordenadas do Google Maps se necessário)

Especifique a capacidade do imóvel

Selecione o tipo de propriedade e quarto

Configure as regras e políticas

Clique no botão "🔮 Prever Valor do Imóvel"

Veja o resultado:

O valor previsto aparecerá em destaque

Use o expander "📋 Ver features enviadas" para detalhes técnicos

Baixe o resultado em CSV se desejar

🔧 Tecnologias Utilizadas
🐍 Backend & Data Science
Python 3.11: Linguagem principal

Pandas: Manipulação de dados

NumPy: Computação numérica

Scikit-learn: Machine Learning

Joblib: Serialização do modelo

📊 Visualização & Análise
Matplotlib: Gráficos estáticos

Seaborn: Visualização estatística

Plotly: Gráficos interativos

🌐 Deploy & Interface
Streamlit: Framework para aplicações web

Plotly Express: Mapas interativos

🛠️ Ferramentas de Desenvolvimento
Jupyter Notebook: Análise exploratória

Virtualenv: Ambiente virtual

Git: Controle de versão