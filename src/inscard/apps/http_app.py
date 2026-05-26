from __future__ import annotations

from contextlib import asynccontextmanager

from fastapi import FastAPI

from inscard.composition import build_container, init_schema
from inscard.modules.board.public import build_http_router


def create_app() -> FastAPI:
    container = build_container()

    @asynccontextmanager
    async def lifespan(_: FastAPI):
        await init_schema(container)
        yield
        await container.engine.dispose()

    app = FastAPI(title="inscard", lifespan=lifespan)
    use_cases = container.board.use_cases
    app.include_router(
        build_http_router(
            create_card=use_cases.create_card,
            create_sprint=use_cases.create_sprint,
            get_card=use_cases.get_card,
            list_sprint_cards=use_cases.list_sprint_cards,
            list_sprints=use_cases.list_sprints,
            update_card_status=use_cases.update_card_status,
        )
    )

    @app.get("/health")
    async def health() -> dict[str, str]:
        return {"status": "ok"}

    return app


app = create_app()


def run() -> None:
    import uvicorn

    uvicorn.run("inscard.apps.http_app:app", host="0.0.0.0", port=8000, reload=False)


if __name__ == "__main__":
    run()
