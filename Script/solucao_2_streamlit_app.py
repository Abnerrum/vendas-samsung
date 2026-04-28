"""
╔══════════════════════════════════════════════════════════════════╗
║   SOLUÇÃO 2 — FORMULÁRIO PRÓPRIO COM STREAMLIT                  ║
║   Interface web completa — Cadastro de Vendas - SMB         ║
╚══════════════════════════════════════════════════════════════════╝

Como rodar este arquivo:
─────────────────────────────────────────────────────────────────
  1. Instale o Streamlit (apenas uma vez):
       pip install streamlit

  2. Execute no terminal:
       streamlit run solucao_2_streamlit_app.py

Instalações necessárias:
    pip install streamlit pandas openpyxl
"""

import streamlit as st
import pandas as pd
import os
import base64
from datetime import datetime

# ─────────────────────────────────────────────────────────────────
# CONFIGURAÇÃO DA PÁGINA
# ─────────────────────────────────────────────────────────────────

st.set_page_config(
    page_title="Samsung - Cadastro de Vendas - SMB",
    page_icon="📱",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# --- CONFIGURAÇÃO DE ACESSO ---
SENHA_ADMIN = "admin123"  # <--- ALTERE SUA SENHA AQUI

# Função para converter imagem local em base64 para o CSS/HTML
def get_base64_of_bin_file(bin_file):
    if os.path.exists(bin_file):
        with open(bin_file, 'rb') as f:
            data = f.read()
        return base64.b64encode(data).decode()
    return ""

# Tenta carregar a logo da Samsung
logo_html = ""
bin_str = get_base64_of_bin_file("samsung_logo.png")
if bin_str:
    logo_html = f'<img src="data:image/png;base64,{bin_str}" style="height: 40px; margin-bottom: 15px;">'

# ─────────────────────────────────────────────────────────────────
# ESTILOS PERSONALIZADOS (CSS agressivo injetado no Streamlit)
# ─────────────────────────────────────────────────────────────────

st.markdown(f"""
<style>
    /* Forçar fundo da aplicação */
    .stApp, [data-testid="stAppViewContainer"] {{
        background-color: #f0f4f8 !important;
    }}

    /* Cabeçalho personalizado Samsung */
    div.header-box {{
        background: linear-gradient(135deg, #034EA2 0%, #002E6E 100%) !important;
        border-radius: 12px !important;
        padding: 28px 32px !important;
        margin-bottom: 28px !important;
        box-shadow: 0 4px 20px rgba(0,0,0,0.15) !important;
        text-align: center;
    }}
    div.header-box h1 {{ 
        color: #ffffff !important; 
        margin: 0 !important; 
        font-size: 1.8rem !important;
        font-weight: 700 !important;
    }}
    div.header-box p {{ 
        color: #e0e0e0 !important; 
        margin: 6px 0 0 !important; 
        font-size: 0.95rem !important; 
    }}

    /* Estilização agressiva para o formulário */
    [data-testid="stForm"] {{
        background-color: #ffffff !important;
        border-radius: 12px !important;
        padding: 28px 32px !important;
        box-shadow: 0 2px 12px rgba(0,0,0,0.08) !important;
        border: 1px solid #e0e0e0 !important;
    }}

    /* Badge de sucesso */
    div.success-box {{
        background-color: #d4edda !important;
        border: 1px solid #28a745 !important;
        border-radius: 10px !important;
        padding: 20px 24px !important;
        color: #155724 !important;
        font-size: 1rem !important;
        margin-top: 20px !important;
    }}

    /* Rodapé */
    div.footer {{ 
        text-align: center !important; 
        color: #666 !important; 
        font-size: 0.82rem !important; 
        margin-top: 40px !important;
        padding-bottom: 20px !important;
    }}

    /* Botão principal Samsung Style */
    div.stButton > button {{
        background: #034EA2 !important;
        color: white !important;
        border: none !important;
        border-radius: 8px !important;
        padding: 12px 32px !important;
        font-size: 1rem !important;
        font-weight: 600 !important;
        width: 100% !important;
        cursor: pointer !important;
        transition: all 0.2s ease !important;
    }}
    
    div.stButton > button:hover {{
        background: #002E6E !important;
        transform: translateY(-1px) !important;
        box-shadow: 0 4px 8px rgba(0, 0, 0, 0.2) !important;
    }}

    /* Ajuste de inputs */
    [data-testid="stTextInput"] input, [data-testid="stTextArea"] textarea {{
        border-radius: 6px !important;
    }}
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────────
# CABEÇALHO
# ─────────────────────────────────────────────────────────────────

st.markdown(f"""
<div class="header-box">
    {logo_html}
    <h1>📱 Cadastro de Vendas - SMB</h1>
    <p>Preencha os dados abaixo para registrar uma nova venda Samsung</p>
</div>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────────
# ARQUIVO DE DADOS
# ─────────────────────────────────────────────────────────────────

ARQUIVO_DADOS = "vendas_cadastradas.xlsx"


def carregar_vendas() -> pd.DataFrame:
    colunas = ["Vendedor", "Data da Venda", "Nº Pedido", "Nome do Cliente", "Valor da Venda", "Arquivo Enviado", "Data/Hora Registro"]
    if os.path.exists(ARQUIVO_DADOS):
        try:
            return pd.read_excel(ARQUIVO_DADOS)
        except Exception:
            return pd.DataFrame(columns=colunas)
    return pd.DataFrame(columns=colunas)


def salvar_venda(nova_venda: dict) -> pd.DataFrame:
    df = carregar_vendas()
    nova_linha = pd.DataFrame([nova_venda])
    df = pd.concat([df, nova_linha], ignore_index=True)
    df.to_excel(ARQUIVO_DADOS, index=False)
    return df


# ─────────────────────────────────────────────────────────────────
# FORMULÁRIO PRINCIPAL
# ─────────────────────────────────────────────────────────────────

with st.form(key="form_venda", clear_on_submit=True):

    st.markdown("### 👤 Identificação do Vendedor")

    # 1. Nome do Vendedor
    nome_vendedor = st.text_input(
        label="Nome completo do vendedor *",
        placeholder="Ex: Ana Souza",
    )

    st.markdown("---")
    st.markdown("### 🔢 Detalhes da Venda")

    # 2. Data da Venda
    data_venda = st.date_input(
        label="Data da venda *",
        value=datetime.today(),
    )

    # 3. Número do Pedido
    numero_pedido = st.text_input(
        label="Número do pedido *",
        placeholder="Ex: PED-2024-001",
    )

    st.markdown("---")
    st.markdown("### 👤 Informações do Cliente")

    # 4. Nome do Cliente
    nome_cliente = st.text_input(
        label="Nome completo do cliente *",
        placeholder="Ex: João Silva",
    )

    # 5. Valor da Venda
    valor_venda = st.number_input(
        label="Valor da venda (R$) *",
        min_value=0.0,
        format="%.2f",
        step=0.01,
    )

    st.markdown("---")
    st.markdown("### 📎 Comprovação")

    # 6. Anexo (Comprovante)
    arquivo_comprovante = st.file_uploader(
        label="Anexar comprovante (opcional)",
        type=["pdf", "png", "jpg", "jpeg", "webp"],
    )

    st.caption("* Campos obrigatórios")

    enviado = st.form_submit_button(
        label="✅  Cadastrar Venda",
        use_container_width=True,
    )


# ─────────────────────────────────────────────────────────────────
# PROCESSAMENTO
# ─────────────────────────────────────────────────────────────────

if enviado:
    erros = []
    if not nome_vendedor.strip():
        erros.append("O **nome do vendedor** é obrigatório.")
    if not numero_pedido.strip():
        erros.append("O **número do pedido** é obrigatório.")
    if not nome_cliente.strip():
        erros.append("O **nome do cliente** é obrigatório.")
    if valor_venda <= 0:
        erros.append("O **valor da venda** deve ser maior que zero.")

    if erros:
        for erro in erros:
            st.error(f"⚠️ {erro}")
    else:
        nome_arquivo = "—"
        if arquivo_comprovante is not None:
            pasta_comprovantes = "comprovantes"
            os.makedirs(pasta_comprovantes, exist_ok=True)
            caminho_arquivo = os.path.join(pasta_comprovantes, arquivo_comprovante.name)
            with open(caminho_arquivo, "wb") as f:
                f.write(arquivo_comprovante.getbuffer())
            nome_arquivo = arquivo_comprovante.name

        nova_venda = {
            "Vendedor":         nome_vendedor.strip(),
            "Data da Venda":    data_venda.strftime("%d/%m/%Y"),
            "Nº Pedido":        numero_pedido.strip(),
            "Nome do Cliente":  nome_cliente.strip(),
            "Valor da Venda":   f"R$ {valor_venda:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."),
            "Arquivo Enviado":  nome_arquivo,
            "Data/Hora Registro": datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
        }

        df_atualizado = salvar_venda(nova_venda)

        st.balloons()
        st.markdown(f"""
        <div class="success-box">
            <strong>🎉 Venda cadastrada com sucesso!</strong><br><br>
            <b>Vendedor:</b>   {nova_venda['Vendedor']}<br>
            <b>Data da Venda:</b> {nova_venda['Data da Venda']}<br>
            <b>Nº Pedido:</b>  {nova_venda['Nº Pedido']}<br>
            <b>Cliente:</b>   {nova_venda['Nome do Cliente']}<br>
            <b>Valor:</b>     {nova_venda['Valor da Venda']}<br>
            <b>Comprovante:</b> {nome_arquivo}
        </div>
        """, unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────────
# BARRA LATERAL - ACESSO ADMINISTRATIVO
# ─────────────────────────────────────────────────────────────────

with st.sidebar:
    st.title("🔐 Área Restrita")
    senha_digitada = st.text_input("Senha de Administrador", type="password")
    
    is_admin = (senha_digitada == SENHA_ADMIN)
    
    if senha_digitada and not is_admin:
        st.error("Senha incorreta!")
    elif is_admin:
        st.success("Acesso Liberado!")

# ─────────────────────────────────────────────────────────────────
# HISTÓRICO (APENAS PARA ADMIN)
# ─────────────────────────────────────────────────────────────────

if is_admin:
    st.markdown("---")
    st.markdown("### 📊 Painel Administrativo - Histórico de Vendas")
    df = carregar_vendas()
    if df.empty:
        st.info("Nenhuma venda cadastrada ainda.")
    else:
        st.dataframe(df, use_container_width=True, hide_index=True)
        st.caption(f"Total de vendas: **{len(df)}**")

        if os.path.exists(ARQUIVO_DADOS):
            with open(ARQUIVO_DADOS, "rb") as f:
                st.download_button(
                    label="⬇️  Baixar histórico completo (Excel)",
                    data=f,
                    file_name=ARQUIVO_DADOS,
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                )
else:
    # Mensagem discreta para quem não é admin
    st.markdown("---")
    st.caption("🔒 Área de histórico restrita a administradores.")


# ─────────────────────────────────────────────────────────────────
# RODAPÉ
# ─────────────────────────────────────────────────────────────────

st.markdown("""
<div class="footer">
    📱 Sistema de Cadastro de Vendas Samsung · Desenvolvido com Streamlit<br>
    Os dados são salvos localmente em <code>vendas_cadastradas.xlsx</code>
</div>
""", unsafe_allow_html=True)
