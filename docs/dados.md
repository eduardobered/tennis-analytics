# Dados

## Fonte

Acervo histórico de Jeff Sackmann / Tennis Abstract, licença
[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.pt-br).
Os resultados ficam em um arquivo CSV por temporada (`atp_matches_AAAA.csv` e
`wta_matches_AAAA.csv`), com 49 colunas: torneio, vencedor, perdedor, placar,
estatísticas de saque e ranking.

### Pendência: origem do download

Em 28/12/2026, os repositórios originais `JeffSackmann/tennis_atp` e
`JeffSackmann/tennis_wta` respondiam 404 no GitHub. É preciso definir de onde baixar o
acervo antes de implementar o download. Uma opção a avaliar é o espelho
[Aneeshers/tennis-sackmann-archive](https://huggingface.co/datasets/Aneeshers/tennis-sackmann-archive),
mantido por terceiros, que declara a mesma licença e preserva os READMEs originais.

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
