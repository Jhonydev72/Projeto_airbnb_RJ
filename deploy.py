import pandas as pd
import streamlit as st
import joblib
import re

# Configurar encoding
st.set_page_config(page_title="Previsão Airbnb", page_icon="🏠")

# Título
st.title("🏠 Previsão de Preços do Airbnb")
st.markdown("Preencha os dados abaixo para prever o valor da diária:")

# Carregar modelo UMA VEZ no início (mais eficiente)
@st.cache_resource
def carregar_modelo():
    try:
        modelo = joblib.load('modelo.joblib')
        return modelo
    except UnicodeDecodeError:
        modelo = joblib.load('modelo.joblib', encoding='latin1')
        return modelo
    except Exception as e:
        st.error(f"Erro ao carregar modelo: {e}")
        return None

modelo = carregar_modelo()

# VERIFICAR AS FEATURES DO MODELO
if modelo is not None:
    try:
        # Tentar obter feature names do modelo
        if hasattr(modelo, 'feature_names_in_'):
            features_do_modelo = modelo.feature_names_in_
            st.sidebar.info(f"Modelo treinado com {len(features_do_modelo)} features")
        else:
            # Para modelos mais antigos
            st.sidebar.info("Modelo carregado (não foi possível verificar features)")
    except:
        pass

# Dicionários de dados - USAR EXATAMENTE OS MESMOS NOMES DO TREINO
x_numericos = {
    'latitude': 0, 
    'longitude': 0, 
    'accommodates': 0, 
    'bathrooms': 0, 
    'bedrooms': 0, 
    'beds': 0, 
    'extra_people': 0,
    'minimum_nights': 0, 
    'ano': 0, 
    'mes': 0, 
    'n_amenities': 0, 
    'host_listings_count': 0
}

x_tf = {
    'host_is_superhost': 0, 
    'instant_bookable': 0
}

# USAR EXATAMENTE OS MESMOS VALORES DO TREINO
x_listas = {
    'property_type': ['Apartment', 'Bed and breakfast', 'Condominium', 'Guest suite', 
                      'Guesthouse', 'Hostel', 'House', 'Loft', 'Serviced apartment'],
    'room_type': ['Entire home/apt', 'Hotel room', 'Private room', 'Shared room'],
    'cancellation_policy': ['flexible', 'moderate', 'strict', 'strict_14_with_grace_period']
}

# FUNÇÃO PARA CRIAR NOMES IDÊNTICOS AOS DO TREINO
def criar_nome_feature(item, valor):
    """Cria nome de feature no mesmo formato usado no treino"""
    # Para bed_type, verificar se existe no modelo
    if item == 'property_type' and valor == 'Outros':
        return None  # Não incluir se não existir no modelo
    
    # Criar nome exatamente como no treino
    nome = f"{item}_{valor}"
    return nome

# Inicializar dicionário com TODAS as features do modelo
dicionario = {}

# Primeiro, inicializar todas as features numéricas e booleanas como 0
for chave in list(x_numericos.keys()) + list(x_tf.keys()):
    dicionario[chave] = 0

# Depois, criar features categóricas
features_categoricas = []
for item in x_listas:
    for valor in x_listas[item]:
        nome_feature = criar_nome_feature(item, valor)
        if nome_feature:
            features_categoricas.append(nome_feature)
            dicionario[nome_feature] = 0

# Sidebar para inputs
with st.sidebar:
    st.header("📊 Dados do Imóvel")
    
    # Inputs numéricos
    st.subheader("Dados Numéricos")
    for item in x_numericos:
        if item in ['latitude', 'longitude']:
            valor = st.number_input(
                f'{item.replace("_", " ").title()}', 
                step=0.00001, 
                value=0.0, 
                format="%.5f"
            )
        elif item == 'extra_people':
            valor = st.number_input(
                f'{item.replace("_", " ").title()}', 
                step=0.01, 
                value=0.0
            )
        else:
            valor = st.number_input(
                f'{item.replace("_", " ").title()}', 
                step=1, 
                value=0
            )
        x_numericos[item] = valor
    
    # Inputs Sim/Não
    st.subheader("Características")
    for item in x_tf:
        valor = st.selectbox(f'{item.replace("_", " ").title()}', ('Sim', 'Não'))
        x_tf[item] = 1 if valor == "Sim" else 0
    
    # Inputs de listas - MANTER EXATAMENTE OS MESMOS VALORES
    st.subheader("Categorias")
    selecoes = {}
    for item in x_listas:
        valor_selecionado = st.selectbox(f'{item.replace("_", " ").title()}', x_listas[item])
        selecoes[item] = valor_selecionado

# Botão de previsão
botao = st.button('🔮 Prever Valor do Imóvel', type="primary")

if botao and modelo is not None:
    try:
        # Criar novo dicionário com TODAS as features
        dados_previsao = {}
        
        # Adicionar features numéricas
        for chave, valor in x_numericos.items():
            dados_previsao[chave] = valor
        
        # Adicionar features booleanas
        for chave, valor in x_tf.items():
            dados_previsao[chave] = valor
        
        # Adicionar features categóricas - APENAS A SELECIONADA = 1, outras = 0
        for item, valor_selecionado in selecoes.items():
            for valor_possivel in x_listas[item]:
                nome_feature = criar_nome_feature(item, valor_possivel)
                if nome_feature:
                    # Marcar 1 apenas para o valor selecionado
                    dados_previsao[nome_feature] = 1 if valor_possivel == valor_selecionado else 0
        
        # Criar DataFrame
        valores_x = pd.DataFrame(dados_previsao, index=[0])
        
        # VERIFICAR SE AS FEATURES BATEM
        if hasattr(modelo, 'feature_names_in_'):
            features_necessarias = set(modelo.feature_names_in_)
            features_enviadas = set(valores_x.columns)
            
            # Adicionar features faltantes como 0
            for feature in features_necessarias - features_enviadas:
                if feature not in ['price', 'bed_type_Real Bed', 'bed_type_other', 'property_type_Outros']:
                    valores_x[feature] = 0
            
            # Remover features extras
            valores_x = valores_x.reindex(columns=modelo.feature_names_in_, fill_value=0)
        
        # Fazer previsão
        preco = modelo.predict(valores_x)
        
        # Mostrar resultado
        st.success("✅ Previsão realizada com sucesso!")
        
        # Criar métrica visual
        col1, col2, col3 = st.columns(3)
        with col2:
            st.metric(
                label="💵 Valor Previsto da Diária",
                value=f"R$ {preco[0]:.2f}",
                delta=None
            )
        
        # Mostrar detalhes
        with st.expander("📋 Ver features enviadas"):
            st.write(f"Total de features: {len(valores_x.columns)}")
            st.dataframe(valores_x.T.rename(columns={0: 'Valor'}))
            
    except Exception as e:
        st.error(f"❌ Erro ao fazer previsão: {str(e)[:200]}")
        
        # Debug: mostrar features
        with st.expander("🔍 Debug - Features"):
            if 'valores_x' in locals():
                st.write("Features enviadas:", list(valores_x.columns))
            if hasattr(modelo, 'feature_names_in_'):
                st.write("Features esperadas:", list(modelo.feature_names_in_))