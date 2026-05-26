# inscard — backend

Sprint board with AI-friendly structured cards, exposed via REST and MCP.

## Stack

- Python 3.12 / uv
- FastAPI + Pydantic v2
- SQLAlchemy 2 async + aiosqlite
- MCP server (FastMCP)
- Alembic for migrations

## Layout

```
src/inscard/
├── main.py              # CLI entry (inscard http | inscard mcp)
├── composition/         # composition root — wires features (one file per feature)
├── apps/                # app factories (http_app, mcp_app)
└── modules/             # features as peers
    ├── core/            # shared kernel: Result, DomainError, UoW base, …
    └── board/           # sprint board feature (ports/inbound, outbound, usecases, …)
```

## Run

```bash
uv sync                              # install deps
uv run alembic upgrade head          # apply migrations
uv run inscard http                  # HTTP API on :8000
uv run inscard mcp                   # MCP over stdio (default, for Claude Desktop)
uv run inscard mcp --transport streamable-http --port 8001
```

## Connect Claude Code

**Local (stdio):**
```bash
claude mcp add inscard -- uv --directory $(pwd) run inscard-mcp
```

**Remote (HTTP, deployed):**
```bash
claude mcp add --transport http inscard https://your-host/mcp \
  --header "Authorization: Bearer $INSCARD_MCP_API_KEY"
```

## Migrations

```bash
uv run alembic revision --autogenerate -m "message"
uv run alembic upgrade head
```

## Tooling

`ruff` + `ty` configured under `[tool.ruff]` / `[tool.ty]` in `pyproject.toml`.
VS Code settings in `.vscode/`.
