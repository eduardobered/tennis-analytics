# Dados

## Fonte

Acervo histórico de Jeff Sackmann / Tennis Abstract, licença
[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.pt-br).
Os resultados ficam em um arquivo CSV por temporada (`atp_matches_AAAA.csv` e
`wta_matches_AAAA.csv`), com 49 colunas: torneio, vencedor, perdedor, placar,
estatísticas de saque e ranking.

### Origem do download

Os repositórios originais `JeffSackmann/tennis_atp` e `JeffSackmann/tennis_wta` estão fora do
ar (respondiam 404 no GitHub em 30/12/2026). Por isso, o acervo é baixado do espelho
[Aneeshers/tennis-sackmann-archive](https://huggingface.co/datasets/Aneeshers/tennis-sackmann-archive),
mantido por terceiros, que declara a mesma licença e preserva os READMEs originais.

- **O que é baixado:** as partidas de simples das chaves principais, ATP e WTA, de 1968 a
  2026. São 118 arquivos, cerca de 67 MB. O espelho tem outros dados (rankings, duplas,
  torneios menores e ponto a ponto), que não são usados.
- **Até quando vai:** Roland Garros de 2026. Como os originais saíram do ar, não há previsão
  de novas partidas.
- **Versão fixa:** o download usa sempre a revisão `8ac86f7` do espelho, e cada arquivo é
  conferido com o SHA-256 em `pipeline/src/tenis_pipeline/acervo.sha256`.
- **Autenticidade:** em 30/12/2026, os arquivos foram comparados com forks dos repositórios
  originais. Os 59 da ATP e 58 dos 59 da WTA são idênticos. O `wta_matches_2026.csv` é mais
  novo que o dos forks encontrados e não pôde ser confirmado.

Para baixar:

```bash
cd pipeline
uv run baixar-dados
```

O comando pode ser repetido: ele só baixa o que falta ou está corrompido.

## Onde ficam os arquivos

| Pasta                      | Conteúdo                                | No Git? |
| -------------------------- | --------------------------------------- | ------- |
| `data/raw/`                | CSVs originais, sem alteração           | Não     |
| `data/processed/`          | Resultados calculados pelo pipeline     | Não     |
| `pipeline/tests/fixtures/` | Partidas inventadas, usadas nos testes  | Sim     |

## Por que os dados não são versionados

- **Tamanho:** o Git guarda todas as versões de cada arquivo para sempre, e os CSVs
  deixariam o repositório pesado.
- **Reprodutibilidade:** o que importa versionar é o código que baixa e transforma os
  dados. Com ele, qualquer pessoa recria as duas pastas.
- **Licença:** versionar os CSVs em um repositório público seria redistribuir o acervo,
  com as obrigações da CC BY-NC-SA. É mais simples apontar para a fonte.
