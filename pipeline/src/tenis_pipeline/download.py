"""Baixa o acervo de Jeff Sackmann para data/raw/.

A origem é um espelho mantido por terceiros, porque os repositórios originais saíram do ar.
O download usa uma revisão fixa e confere o SHA-256 de cada arquivo com a lista em
acervo.sha256. Mais detalhes em docs/dados.md.
"""

import hashlib
import time
from concurrent.futures import ThreadPoolExecutor
from http.client import HTTPException
from importlib.resources import files
from pathlib import Path
from urllib.request import urlopen

REVISAO = "8ac86f7c62889b5d5c4cfec4c6403edcb8c5d993"
URL_BASE = f"https://huggingface.co/datasets/Aneeshers/tennis-sackmann-archive/resolve/{REVISAO}"
PASTA_RAW = Path(__file__).resolve().parents[3] / "data" / "raw"

TENTATIVAS = 3
ESPERA_SEGUNDOS = 2
DOWNLOADS_SIMULTANEOS = 8


def ler_lista_do_acervo() -> dict[str, str]:
    """Devolve o SHA-256 esperado de cada arquivo, indexado pelo nome."""
    texto = files("tenis_pipeline").joinpath("acervo.sha256").read_text(encoding="utf-8")
    return {nome: sha256 for sha256, nome in (linha.split() for linha in texto.splitlines())}


def baixar_arquivo(nome: str, sha256: str, destino: Path, url_base: str = URL_BASE) -> bool:
    """Baixa um arquivo e devolve True, ou False se ele já estava íntegro no destino."""
    caminho = destino / nome
    if caminho.exists() and _calcular_sha256(caminho.read_bytes()) == sha256:
        return False

    circuito = nome.split("_")[0]  # "atp" ou "wta", que são as pastas do espelho
    conteudo = _obter(f"{url_base}/{circuito}/{nome}")
    if _calcular_sha256(conteudo) != sha256:
        raise ValueError("o conteúdo baixado é diferente do esperado")

    # Grava em um arquivo temporário para uma interrupção não deixar um CSV pela metade.
    temporario = caminho.with_suffix(".part")
    temporario.write_bytes(conteudo)
    temporario.replace(caminho)
    return True


def baixar_acervo(
    lista: dict[str, str], destino: Path, url_base: str = URL_BASE
) -> tuple[int, dict[str, str]]:
    """Baixa os arquivos que faltam. Devolve quantos foram baixados e as falhas por nome."""
    destino.mkdir(parents=True, exist_ok=True)
    baixados = 0
    falhas = {}
    with ThreadPoolExecutor(DOWNLOADS_SIMULTANEOS) as executor:
        tarefas = {
            nome: executor.submit(baixar_arquivo, nome, sha256, destino, url_base)
            for nome, sha256 in lista.items()
        }
        for nome, tarefa in tarefas.items():
            try:
                baixados += tarefa.result()
            except (OSError, HTTPException, ValueError) as erro:
                falhas[nome] = str(erro)
    return baixados, falhas


def main() -> int:
    lista = ler_lista_do_acervo()
    print(f"Conferindo {len(lista)} arquivos em {PASTA_RAW}")
    baixados, falhas = baixar_acervo(lista, PASTA_RAW)

    print(f"Baixados: {baixados}. Já estavam íntegros: {len(lista) - baixados - len(falhas)}.")
    for nome, erro in falhas.items():
        print(f"Falhou: {nome}: {erro}")
    return 1 if falhas else 0


def _calcular_sha256(conteudo: bytes) -> str:
    return hashlib.sha256(conteudo).hexdigest()


def _obter(url: str) -> bytes:
    for tentativa in range(1, TENTATIVAS + 1):
        try:
            with urlopen(url, timeout=60) as resposta:
                return resposta.read()
        except (OSError, HTTPException):
            if tentativa == TENTATIVAS:
                raise
            time.sleep(ESPERA_SEGUNDOS * tentativa)
    raise AssertionError("inalcançável")
