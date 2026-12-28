"""Teste de exemplo: lê o CSV de partidas inventadas e confere o formato."""

from pathlib import Path

import pandas as pd
import pytest

ARQUIVO_PARTIDAS = Path(__file__).parent / "fixtures" / "atp_matches_exemplo.csv"

# Colunas dos arquivos atp_matches_AAAA.csv de Jeff Sackmann, na ordem original.
COLUNAS_SACKMANN = [
    "tourney_id",
    "tourney_name",
    "surface",
    "draw_size",
    "tourney_level",
    "tourney_date",
    "match_num",
    "winner_id",
    "winner_seed",
    "winner_entry",
    "winner_name",
    "winner_hand",
    "winner_ht",
    "winner_ioc",
    "winner_age",
    "loser_id",
    "loser_seed",
    "loser_entry",
    "loser_name",
    "loser_hand",
    "loser_ht",
    "loser_ioc",
    "loser_age",
    "score",
    "best_of",
    "round",
    "minutes",
    "w_ace",
    "w_df",
    "w_svpt",
    "w_1stIn",
    "w_1stWon",
    "w_2ndWon",
    "w_SvGms",
    "w_bpSaved",
    "w_bpFaced",
    "l_ace",
    "l_df",
    "l_svpt",
    "l_1stIn",
    "l_1stWon",
    "l_2ndWon",
    "l_SvGms",
    "l_bpSaved",
    "l_bpFaced",
    "winner_rank",
    "winner_rank_points",
    "loser_rank",
    "loser_rank_points",
]


@pytest.fixture
def partidas() -> pd.DataFrame:
    return pd.read_csv(ARQUIVO_PARTIDAS)


def test_tem_as_colunas_do_formato_sackmann(partidas: pd.DataFrame) -> None:
    assert list(partidas.columns) == COLUNAS_SACKMANN


def test_tem_vinte_partidas_sem_repeticao(partidas: pd.DataFrame) -> None:
    assert len(partidas) == 20
    assert not partidas.duplicated(["tourney_id", "match_num"]).any()


@pytest.mark.parametrize("lado", ["w", "l"])
def test_estatisticas_de_saque_sao_coerentes(partidas: pd.DataFrame, lado: str) -> None:
    # Partidas decididas por W/O não têm estatísticas.
    jogadas = partidas[partidas["score"] != "W/O"]
    segundo_saque = jogadas[f"{lado}_svpt"] - jogadas[f"{lado}_1stIn"]

    assert (jogadas[f"{lado}_1stWon"] <= jogadas[f"{lado}_1stIn"]).all()
    assert (jogadas[f"{lado}_2ndWon"] <= segundo_saque).all()
    assert (jogadas[f"{lado}_bpSaved"] <= jogadas[f"{lado}_bpFaced"]).all()
