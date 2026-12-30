# pipeline

Código Python que baixa, limpa e calcula as estatísticas exibidas no site.

```bash
uv sync                  # cria o .venv e instala as dependências
uv run baixar-dados      # baixa o acervo para data/raw/ (cerca de 67 MB)
uv run pytest            # testes
uv run ruff check        # lint
uv run ruff format       # formatação
```

- `src/tenis_pipeline/`: o pacote Python
- `tests/`: testes automatizados
- `tests/fixtures/`: dados pequenos e **inventados**, usados só nos testes

A origem dos dados e a forma de conferi-los estão em [docs/dados.md](../docs/dados.md).
