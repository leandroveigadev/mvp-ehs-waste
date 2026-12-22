from datetime import date

import pandas as pd
import pytest

from core.analyzer import custo_medio_por_tonelada, identificar_alertas

HOJE = date(2026, 1, 31)


def _mtr(numero, status, dias, peso=1.0, custo=100.0):
    emissao = pd.Timestamp(HOJE) - pd.Timedelta(days=dias)
    return {
        "numero_mtr": numero,
        "status": status,
        "data_emissao": emissao,
        "peso_toneladas": peso,
        "custo_frete": custo,
    }


def test_em_transporte_ha_mais_de_7_dias_gera_alerta():
    df = pd.DataFrame([_mtr("A", "Em Transporte", 8)])
    alertas = identificar_alertas(df, hoje=HOJE)
    assert list(alertas["numero_mtr"]) == ["A"]


def test_em_transporte_ha_exatamente_7_dias_nao_gera_alerta():
    df = pd.DataFrame([_mtr("A", "Em Transporte", 7)])
    assert identificar_alertas(df, hoje=HOJE).empty


def test_manifesto_entregue_nao_gera_alerta_mesmo_antigo():
    df = pd.DataFrame([_mtr("A", "Entregue", 30)])
    assert identificar_alertas(df, hoje=HOJE).empty


def test_outros_status_nao_geram_alerta():
    df = pd.DataFrame([_mtr("A", "Emitido", 20), _mtr("B", "Cancelado", 20)])
    assert identificar_alertas(df, hoje=HOJE).empty


def test_apenas_manifestos_criticos_sao_retornados():
    df = pd.DataFrame([
        _mtr("A", "Em Transporte", 10),
        _mtr("B", "Em Transporte", 2),
        _mtr("C", "Entregue", 15),
    ])
    assert list(identificar_alertas(df, hoje=HOJE)["numero_mtr"]) == ["A"]


def test_custo_por_tonelada_e_media_ponderada():
    df = pd.DataFrame([
        _mtr("A", "Entregue", 1, peso=2.0, custo=400.0),
        _mtr("B", "Entregue", 1, peso=8.0, custo=600.0),
    ])
    # (400 + 600) / (2 + 8) = 100 R$/t
    assert custo_medio_por_tonelada(df) == pytest.approx(100.0)


def test_custo_por_tonelada_sem_registros_retorna_zero():
    df = pd.DataFrame(columns=["peso_toneladas", "custo_frete"])
    assert custo_medio_por_tonelada(df) == 0.0
