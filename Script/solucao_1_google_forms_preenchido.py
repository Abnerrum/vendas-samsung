"""
╔══════════════════════════════════════════════════════════════════╗
║   SOLUÇÃO 1 — GERADOR DE LINK DO GOOGLE FORMS PRÉ-PREENCHIDO    ║
║   Funciona no Google Colab, Jupyter Notebook ou ambiente local   ║
╚══════════════════════════════════════════════════════════════════╝

Como funciona:
  O Google Forms aceita parâmetros na URL para pré-preencher campos.
  Cada campo do formulário possui um ID único no formato "entry.XXXXXXX".
  Basta montar a URL com esses parâmetros e os dados já aparecem preenchidos.

Como descobrir o FORM_ID e os entry IDs do SEU formulário:
  1. Abra seu Google Forms no modo de edição.
  2. Clique nos três pontinhos (⋮) > "Obter link pré-preenchido".
  3. Preencha cada campo com um texto de teste e clique em "Obter link".
  4. O link gerado terá o formato:
       https://docs.google.com/forms/d/FORM_ID/viewform?entry.XXXXX=valor1&entry.YYYYY=valor2
  5. Copie o FORM_ID e os entry.XXXXX e substitua nas constantes abaixo.

Instalação necessária:
  pip install requests  (opcional, apenas para verificar se o link responde)
"""

from urllib.parse import urlencode, quote_plus


# ─────────────────────────────────────────────────────────────────
# CONFIGURAÇÃO — SUBSTITUA COM OS DADOS DO SEU FORMULÁRIO
# ─────────────────────────────────────────────────────────────────

# ID do seu Google Forms (aparece na URL do formulário)
# Exemplo de URL: https://docs.google.com/forms/d/1abc123XYZ/edit
#                                                   ^^^^^^^^^^^
FORM_ID = "SEU_FORM_ID_AQUI"

# IDs dos campos do seu formulário (descubra pelo método acima)
ENTRY_NOME_VENDEDOR   = "entry.111111111"   # Substitua pelo ID real
ENTRY_NUMERO_PEDIDO   = "entry.222222222"   # Substitua pelo ID real
ENTRY_ENDERECO        = "entry.333333333"   # Substitua pelo ID real

# URL base do Google Forms
BASE_URL = f"https://docs.google.com/forms/d/{FORM_ID}/viewform"


# ─────────────────────────────────────────────────────────────────
# FUNÇÃO PRINCIPAL — Gera o link pré-preenchido
# ─────────────────────────────────────────────────────────────────

def gerar_link_preenchido(nome_vendedor: str, numero_pedido: str, endereco: str) -> str:
    """
    Gera um link do Google Forms com os campos já preenchidos.

    Parâmetros:
        nome_vendedor  (str): Nome do vendedor responsável pelo pedido.
        numero_pedido  (str): Número ou código identificador do pedido.
        endereco       (str): Endereço completo do cliente para entrega.

    Retorna:
        str: URL completa do formulário com os dados pré-preenchidos.
    """

    # Dicionário mapeando cada entry ID ao seu valor
    parametros = {
        ENTRY_NOME_VENDEDOR: nome_vendedor,
        ENTRY_NUMERO_PEDIDO: numero_pedido,
        ENTRY_ENDERECO:      endereco,
    }

    # urlencode transforma o dicionário em "entry.xxx=valor&entry.yyy=valor2"
    # quote_via=quote_plus converte espaços em "+" e caracteres especiais em %XX
    query_string = urlencode(parametros, quote_via=quote_plus)

    # Monta a URL final
    link_final = f"{BASE_URL}?{query_string}&usp=pp_url"

    return link_final


# ─────────────────────────────────────────────────────────────────
# INTERFACE DE ENTRADA — Coleta os dados do usuário
# ─────────────────────────────────────────────────────────────────

def coletar_dados() -> dict:
    """
    Solicita os dados do pedido via input() no terminal ou Colab.
    Retorna um dicionário com os valores informados.
    """
    print("\n" + "═" * 55)
    print("   📋  CADASTRO DE PEDIDO — Gerador de Link")
    print("═" * 55)

    nome_vendedor = input("\n👤  Nome do vendedor: ").strip()
    if not nome_vendedor:
        raise ValueError("O nome do vendedor não pode ser vazio.")

    numero_pedido = input("🔢  Número do pedido: ").strip()
    if not numero_pedido:
        raise ValueError("O número do pedido não pode ser vazio.")

    print("📍  Endereço do cliente (pressione Enter duas vezes para finalizar):")
    linhas_endereco = []
    while True:
        linha = input()
        if linha == "" and linhas_endereco:
            break
        linhas_endereco.append(linha)
    endereco = " ".join(linhas_endereco).strip()

    return {
        "nome_vendedor": nome_vendedor,
        "numero_pedido": numero_pedido,
        "endereco":      endereco,
    }


# ─────────────────────────────────────────────────────────────────
# EXIBIÇÃO DO RESULTADO
# ─────────────────────────────────────────────────────────────────

def exibir_resultado(dados: dict, link: str) -> None:
    """Imprime o resumo dos dados e o link gerado de forma formatada."""
    print("\n" + "═" * 55)
    print("   ✅  LINK GERADO COM SUCESSO!")
    print("═" * 55)
    print(f"\n  Vendedor  : {dados['nome_vendedor']}")
    print(f"  Pedido nº : {dados['numero_pedido']}")
    print(f"  Endereço  : {dados['endereco']}")
    print("\n  🔗 Link pré-preenchido:")
    print(f"\n  {link}\n")
    print("  Copie o link acima e envie ao cliente ou ao time.")
    print("═" * 55 + "\n")


# ─────────────────────────────────────────────────────────────────
# DEMONSTRAÇÃO SEM GOOGLE FORMS REAL (para testar sem configurar)
# ─────────────────────────────────────────────────────────────────

def demonstracao_com_dados_fixos() -> None:
    """
    Roda uma demonstração com dados fictícios para validar a geração
    do link sem precisar ter um Google Forms real configurado.
    """
    print("\n" + "─" * 55)
    print("  🧪  MODO DEMONSTRAÇÃO (dados fictícios)")
    print("─" * 55)

    dados_teste = {
        "nome_vendedor": "Ana Souza",
        "numero_pedido": "PED-2024-001",
        "endereco":      "Rua das Flores, 123, Apto 4B, São Paulo - SP, 01234-567",
    }

    link = gerar_link_preenchido(**dados_teste)
    exibir_resultado(dados_teste, link)

    print("  💡 Dica: substitua FORM_ID e os entry IDs no topo do")
    print("     arquivo para usar com seu Google Forms real.\n")


# ─────────────────────────────────────────────────────────────────
# PONTO DE ENTRADA
# ─────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    import sys

    # Se FORM_ID não foi configurado, roda apenas a demonstração
    if FORM_ID == "SEU_FORM_ID_AQUI":
        print("\n  ⚠️  FORM_ID não configurado — rodando em modo demonstração.")
        demonstracao_com_dados_fixos()
        sys.exit(0)

    # Fluxo normal: coleta dados e gera link
    try:
        dados = coletar_dados()
        link  = gerar_link_preenchido(**dados)
        exibir_resultado(dados, link)
    except (ValueError, KeyboardInterrupt) as e:
        print(f"\n  ❌  Operação cancelada: {e}\n")
