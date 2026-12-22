import pandas as pd
from sqlalchemy import create_engine
from datetime import datetime

# 1. CONEXÃO COM O BANCO DE DADOS
DB_PATH = "sqlite:///ehs_waste_mvp.db"

def load_data():
    """Conecta no banco SQLite e carrega a tabela MTR inteira para a memória."""
    engine = create_engine(DB_PATH)
    # Lê a tabela inteira e transforma em um DataFrame (tabela virtual do Pandas)
    df = pd.read_sql("SELECT * FROM mtrs_emitidos", engine)
    return df

LIMITE_DIAS_TRANSPORTE = 7


def calcular_dias_em_transito(df, hoje=None):
    """Retorna uma cópia do DataFrame com a coluna 'dias_em_transito'."""
    hoje = pd.to_datetime(hoje if hoje is not None else datetime.now().date())
    df = df.copy()
    df['data_emissao'] = pd.to_datetime(df['data_emissao'])
    df['dias_em_transito'] = (hoje - df['data_emissao']).dt.days
    return df


def identificar_alertas(df, hoje=None):
    """MTRs 'Em Transporte' há MAIS de 7 dias (risco de multa FEPAM/IBAMA)."""
    df = calcular_dias_em_transito(df, hoje)
    return df[(df['status'] == 'Em Transporte') & (df['dias_em_transito'] > LIMITE_DIAS_TRANSPORTE)]


def custo_medio_por_tonelada(df):
    """Custo total de frete dividido pelas toneladas totais (média ponderada)."""
    toneladas = df['peso_toneladas'].sum()
    if toneladas == 0:
        return 0.0
    return df['custo_frete'].sum() / toneladas


def analyze_compliance_and_costs(df):
    """Aplica as regras de negócio EHS e analisa custos logísticos."""
    df = calcular_dias_em_transito(df)
    alertas_multa = identificar_alertas(df)
    custo_medio_ton = custo_medio_por_tonelada(df)

    # Gera o Relatório no Terminal
    print("\n" + "="*50)
    print(" 🏭 RELATÓRIO DE AUDITORIA EHS E LOGÍSTICA")
    print("="*50)
    print(f"Total de MTRs processados: {len(df)}")
    print(f"Custo médio de frete da planta: R$ {custo_medio_ton:.2f} por Tonelada.")
    
    print("\n" + "!"*50)
    print(f" 🚨ALERTAS CRÍTICOS DE COMPLIANCE: {len(alertas_multa)} MTR(s) em risco!")
    print("!"*50)
    
    return alertas_multa

if __name__ == "__main__":
    print("Iniciando varredura de dados...")
    df_mtrs = load_data()
    
    # Executa a análise
    alertas = analyze_compliance_and_costs(df_mtrs)
    
    # Se houver multas potenciais, exibe os detalhes para ação imediata
    if not alertas.empty:
        print("\nDetalhamento dos MTRs com risco de autuação (Em Transporte > 7 dias):")
        # Mostra apenas as colunas mais importantes dos MTRs problemáticos
        colunas_criticas = ['numero_mtr', 'codigo_ibama', 'dias_em_transito', 'distancia_km']
        print(alertas[colunas_criticas].to_string(index=False))