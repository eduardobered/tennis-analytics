# tennis-analytics

Plataforma pública de análises estatísticas de tênis profissional, ATP e WTA.
É um projeto de portfólio, sem fins comerciais, baseado apenas no acervo histórico
de Jeff Sackmann / Tennis Abstract.

> Em construção: por enquanto o repositório contém só a estrutura inicial.

## Como funciona

```
pipeline/   Python: baixa, limpa e calcula as estatísticas
web/        Next.js: site estático que exibe os resultados
docs/       documentação do projeto
```

O pipeline lê os dados brutos em `data/raw/` e grava os resultados em `data/processed/`,
ambos na raiz do repositório e fora do Git. O site é gerado como HTML estático, sem
servidor nem banco de dados em produção.

## Como rodar

### Pipeline

Requer o [uv](https://docs.astral.sh/uv/getting-started/installation/), que instala
sozinho o Python 3.12 se for preciso.

```bash
cd pipeline
uv sync
uv run baixar-dados
uv run pytest
uv run ruff check
uv run ruff format
```

### Site

Requer o Node.js na versão indicada em `web/.nvmrc`.

```bash
cd web
npm ci
npm run dev
```

O site abre em <http://localhost:3000>. Outros comandos: `npm run build` (gera o site em
`web/out/`), `npm run lint`, `npm run typecheck`, `npm test` e `npm run format`.

## Integração contínua

O workflow `.github/workflows/ci.yml` roda em todo pull request e em todo push na `main`,
com dois jobs, `pipeline` e `web`, que executam lint, testes e build.

## Licença do código

O código deste repositório está sob a [licença MIT](LICENSE). Ela não cobre os dados nem as
estatísticas derivadas, que seguem a licença descrita abaixo.

## Dados: atribuição e licença

Os dados são de **Jeff Sackmann / [Tennis Abstract](https://www.tennisabstract.com/)**
([GitHub](https://github.com/JeffSackmann)), sob a licença
[Creative Commons Atribuição-NãoComercial-CompartilhaIgual 4.0 (CC BY-NC-SA 4.0)](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.pt-br).

Na prática:

- **Atribuição:** todo uso deve creditar a fonte, apontar a licença e indicar que houve
  modificações. O rodapé do site faz isso em todas as páginas.
- **Não comercial:** nem os dados nem as estatísticas derivadas podem ter uso comercial.
- **Compartilha igual:** as estatísticas derivadas publicadas aqui seguem a mesma licença.

As partidas em `pipeline/tests/fixtures/` são inventadas e não vêm do acervo.
Mais detalhes em [docs/dados.md](docs/dados.md).
