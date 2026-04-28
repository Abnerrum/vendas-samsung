"""
╔══════════════════════════════════════════════════════════════════╗
║   COLE ESTAS CÉLULAS NO SEU GOOGLE COLAB                        ║
║   Execute uma célula por vez, na ordem apresentada              ║
╚══════════════════════════════════════════════════════════════════╝
"""

# ══════════════════════════════════════════════════════════════════
# CÉLULA 1 — Instalação das dependências
# ══════════════════════════════════════════════════════════════════
"""
# Execute esta célula primeiro
!pip install streamlit pyngrok openpyxl -q
print("✅ Dependências instaladas!")
"""

# ══════════════════════════════════════════════════════════════════
# CÉLULA 2A — SOLUÇÃO 1: Gerador de link do Google Forms
#             (roda direto no Colab, sem servidor)
# ══════════════════════════════════════════════════════════════════
"""
from urllib.parse import urlencode, quote_plus

# ── Configure aqui com seus dados reais ──────────────────────────
FORM_ID               = "SEU_FORM_ID_AQUI"
ENTRY_NOME_VENDEDOR   = "entry.111111111"
ENTRY_NUMERO_PEDIDO   = "entry.222222222"
ENTRY_ENDERECO        = "entry.333333333"
# ─────────────────────────────────────────────────────────────────

BASE_URL = f"https://docs.google.com/forms/d/{FORM_ID}/viewform"

def gerar_link(nome_vendedor, numero_pedido, endereco):
    params = {
        ENTRY_NOME_VENDEDOR: nome_vendedor,
        ENTRY_NUMERO_PEDIDO: numero_pedido,
        ENTRY_ENDERECO:      endereco,
    }
    qs = urlencode(params, quote_via=quote_plus)
    return f"{BASE_URL}?{qs}&usp=pp_url"

# ── Teste com dados fictícios ─────────────────────────────────────
link = gerar_link(
    nome_vendedor = "Ana Souza",
    numero_pedido = "PED-2024-001",
    endereco      = "Rua das Flores, 123, São Paulo - SP",
)
print("🔗 Link gerado:\n")
print(link)
"""

# ══════════════════════════════════════════════════════════════════
# CÉLULA 2B — SOLUÇÃO 2: Streamlit rodando no Colab via ngrok
# ══════════════════════════════════════════════════════════════════
"""
# Passo 1: escreve o app em disco
# (cole o conteúdo completo de solucao_2_streamlit_app.py aqui)
app_code = '''
import streamlit as st
import pandas as pd
import os
from datetime import datetime

st.set_page_config(page_title="Cadastro de Pedidos", page_icon="📦")

st.title("📦 Cadastro de Pedidos")

ARQUIVO_DADOS = "pedidos.xlsx"

def carregar(): 
    return pd.read_excel(ARQUIVO_DADOS) if os.path.exists(ARQUIVO_DADOS) else pd.DataFrame(
        columns=["Data/Hora","Vendedor","Nº Pedido","Endereço","Comprovante"])

def salvar(pedido):
    df = pd.concat([carregar(), pd.DataFrame([pedido])], ignore_index=True)
    df.to_excel(ARQUIVO_DADOS, index=False)
    return df

with st.form("form"):
    nome     = st.text_input("Nome do vendedor *")
    pedido   = st.text_input("Número do pedido *")
    endereco = st.text_area("Endereço do cliente *", height=100)
    arquivo  = st.file_uploader("Comprovante (opcional)", type=["pdf","png","jpg"])
    enviar   = st.form_submit_button("✅ Cadastrar Pedido")

if enviar:
    if not (nome and pedido and endereco):
        st.error("Preencha todos os campos obrigatórios.")
    else:
        nome_arq = arquivo.name if arquivo else "—"
        if arquivo:
            os.makedirs("comprovantes", exist_ok=True)
            with open(f"comprovantes/{arquivo.name}", "wb") as f:
                f.write(arquivo.getbuffer())
        reg = {"Data/Hora": datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
               "Vendedor": nome, "Nº Pedido": pedido,
               "Endereço": endereco, "Comprovante": nome_arq}
        salvar(reg)
        st.success(f"🎉 Pedido {pedido} cadastrado com sucesso!")
        st.balloons()

with st.expander("Ver histórico"):
    df = carregar()
    if df.empty: st.info("Nenhum pedido ainda.")
    else: st.dataframe(df, use_container_width=True)
'''

with open("app_colab.py", "w") as f:
    f.write(app_code)
print("✅ Arquivo app_colab.py criado!")

# Passo 2: inicia o Streamlit + túnel ngrok
import subprocess, time
from pyngrok import ngrok

# Mata processos anteriores (se houver)
subprocess.run(["pkill", "-f", "streamlit"], capture_output=True)
time.sleep(1)

# Inicia o servidor Streamlit em background
processo = subprocess.Popen(
    ["streamlit", "run", "app_colab.py", 
     "--server.port=8501",
     "--server.headless=true",
     "--server.enableCORS=false"],
)
time.sleep(4)

# Abre o túnel público
ngrok.kill()  # Mata túneis anteriores
url_publica = ngrok.connect(8501)
print(f"\\n🌐 Acesse o formulário em:\\n{url_publica}\\n")
print("⚠️  Mantenha esta célula em execução enquanto usar o formulário.")
"""

# ══════════════════════════════════════════════════════════════════
# CÉLULA 3 — (OPCIONAL) Parar o servidor Streamlit
# ══════════════════════════════════════════════════════════════════
"""
# Execute esta célula quando quiser encerrar o formulário
from pyngrok import ngrok
import subprocess

ngrok.kill()
subprocess.run(["pkill", "-f", "streamlit"], capture_output=True)
print("🛑 Servidor encerrado.")
"""
