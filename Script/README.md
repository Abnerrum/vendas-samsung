# 📦 Sistema de Cadastro de Pedidos — Sem API do Google Forms

Projeto Python com **duas soluções independentes** para criar um formulário
de cadastro de pedidos, sem precisar da API oficial do Google Forms.

---

## 📁 Estrutura dos Arquivos

```
cadastro_pedidos/
├── solucao_1_google_forms_preenchido.py   ← Gerador de link pré-preenchido
├── solucao_2_streamlit_app.py             ← Formulário web com Streamlit
├── colab_celulas.py                        ← Células prontas para Google Colab
└── README.md                              ← Este arquivo
```

---

## ✅ Solução 1 — Link do Google Forms Pré-preenchido

**Como funciona:**
O Google Forms aceita parâmetros na URL para pré-preencher campos automaticamente.
O script monta essa URL com os dados do pedido, sem precisar de nenhuma API.

**Como descobrir os IDs dos campos do SEU formulário:**
1. Abra seu Google Forms no modo de edição
2. Clique nos **⋮ três pontinhos** → *Obter link pré-preenchido*
3. Preencha cada campo com um texto de teste e clique em **Obter link**
4. Copie o link gerado. Ele terá este formato:
   ```
   https://docs.google.com/forms/d/FORM_ID/viewform?entry.111111=valor1&entry.222222=valor2
   ```
5. Substitua no arquivo:
   - `FORM_ID` pelo ID real do seu formulário
   - `ENTRY_NOME_VENDEDOR`, `ENTRY_NUMERO_PEDIDO`, `ENTRY_ENDERECO`
     pelos `entry.XXXXXX` correspondentes a cada campo

**Como rodar (local ou Colab):**
```bash
# Local
python solucao_1_google_forms_preenchido.py

# Colab — cole o conteúdo em uma célula e execute
```

---

## ✅ Solução 2 — Formulário Próprio com Streamlit

**Campos disponíveis:**
- 👤 Nome do vendedor (texto)
- 🔢 Número do pedido (texto)
- 📅 Data do pedido (seletor de data)
- 📍 Endereço do cliente (texto longo)
- 📎 Upload de comprovante (PDF, PNG, JPG)

**Funcionalidades:**
- ✅ Validação dos campos obrigatórios
- 💾 Salva pedidos em arquivo Excel local (`pedidos_cadastrados.xlsx`)
- 📊 Histórico de pedidos com tabela interativa
- ⬇️ Download do histórico em Excel
- 🎈 Animação de sucesso ao enviar

**Instalação:**
```bash
pip install streamlit pandas openpyxl
```

**Como rodar localmente:**
```bash
streamlit run solucao_2_streamlit_app.py
# Acesse: http://localhost:8501
```

**Como rodar no Google Colab:**
```python
!pip install streamlit pyngrok openpyxl -q

# Copie o conteúdo do arquivo colab_celulas.py
# e execute as células na ordem indicada
```

---

## 💡 Melhorias Sugeridas

### 💾 Banco de Dados (em vez de Excel)
```python
import sqlite3

conn = sqlite3.connect("pedidos.db")
conn.execute("""
    CREATE TABLE IF NOT EXISTS pedidos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        data_hora TEXT,
        vendedor TEXT,
        numero_pedido TEXT UNIQUE,
        endereco TEXT,
        comprovante TEXT
    )
""")
```

### 📊 Dashboard com gráficos
```python
import streamlit as st
import pandas as pd

df = pd.read_excel("pedidos_cadastrados.xlsx")

# Pedidos por vendedor
st.bar_chart(df["Vendedor"].value_counts())

# Pedidos por dia
df["Data"] = pd.to_datetime(df["Data/Hora"], dayfirst=True).dt.date
st.line_chart(df.groupby("Data").size())
```

### 📧 Envio automático de e-mail ao cadastrar
```python
import smtplib
from email.mime.text import MIMEText

def enviar_confirmacao(email_destino, dados_pedido):
    msg = MIMEText(f"Pedido {dados_pedido['numero']} cadastrado com sucesso!")
    msg["Subject"] = f"Confirmação - Pedido {dados_pedido['numero']}"
    msg["From"] = "seu@email.com"
    msg["To"] = email_destino
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login("seu@email.com", "sua_senha_de_app")
        smtp.send_message(msg)
```

### ☁️ Deploy gratuito na nuvem
- **Streamlit Cloud**: https://streamlit.io/cloud (grátis, conecta ao GitHub)
- **Railway**: https://railway.app
- **Render**: https://render.com

---

## 🧪 Requisitos

| Pacote       | Versão mínima | Para quê                       |
|--------------|---------------|--------------------------------|
| `streamlit`  | 1.30+         | Interface web (Solução 2)      |
| `pandas`     | 2.0+          | Manipulação dos dados          |
| `openpyxl`   | 3.1+          | Leitura/escrita do Excel       |
| `pyngrok`    | 7.0+          | Túnel público (apenas Colab)   |

Instalação completa:
```bash
pip install streamlit pandas openpyxl pyngrok
```
