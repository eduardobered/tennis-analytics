"""Testes do download. Usam uma pasta local no lugar do espelho, sem acessar a internet."""

import hashlib
from pathlib import Path

import pytest

from tenis_pipeline import download

NOME = "atp_matches_2000.csv"
CONTEUDO = b"tourney_id,winner_name\n2000-001,Jogador Inventado\n"
SHA256 = hashlib.sha256(CONTEUDO).hexdigest()


@pytest.fixture(autouse=True)
def sem_espera(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(download, "ESPERA_SEGUNDOS", 0)


@pytest.fixture
def espelho(tmp_path: Path) -> Path:
    pasta = tmp_path / "espelho"
    (pasta / "atp").mkdir(parents=True)
    (pasta / "atp" / NOME).write_bytes(CONTEUDO)
    return pasta


@pytest.fixture
def destino(tmp_path: Path) -> Path:
    pasta = tmp_path / "raw"
    pasta.mkdir()
    return pasta


def test_baixa_o_arquivo_sem_alterar_o_conteudo(espelho: Path, destino: Path) -> None:
    assert download.baixar_arquivo(NOME, SHA256, destino, espelho.as_uri())

    assert (destino / NOME).read_bytes() == CONTEUDO
    assert [arquivo.name for arquivo in destino.iterdir()] == [NOME]


def test_nao_baixa_de_novo_o_que_ja_esta_integro(espelho: Path, destino: Path) -> None:
    (destino / NOME).write_bytes(CONTEUDO)
    (espelho / "atp" / NOME).unlink()

    assert not download.baixar_arquivo(NOME, SHA256, destino, espelho.as_uri())


def test_substitui_arquivo_local_corrompido(espelho: Path, destino: Path) -> None:
    (destino / NOME).write_bytes(CONTEUDO[:10])

    assert download.baixar_arquivo(NOME, SHA256, destino, espelho.as_uri())
    assert (destino / NOME).read_bytes() == CONTEUDO


def test_recusa_conteudo_diferente_do_esperado(espelho: Path, destino: Path) -> None:
    (espelho / "atp" / NOME).write_bytes(b"adulterado")

    with pytest.raises(ValueError, match="diferente do esperado"):
        download.baixar_arquivo(NOME, SHA256, destino, espelho.as_uri())
    assert list(destino.iterdir()) == []


def test_uma_falha_nao_impede_os_outros_downloads(espelho: Path, destino: Path) -> None:
    ausente = "wta_matches_2000.csv"

    baixados, falhas = download.baixar_acervo(
        {ausente: SHA256, NOME: SHA256}, destino, espelho.as_uri()
    )

    assert baixados == 1
    assert list(falhas) == [ausente]


def test_lista_do_acervo_tem_todas_as_temporadas() -> None:
    esperados = {
        f"{circuito}_matches_{ano}.csv" for circuito in ("atp", "wta") for ano in range(1968, 2027)
    }
    assert set(download.ler_lista_do_acervo()) == esperados
