"""FastAPI sidecar entrypoint."""
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.api.routes import router
from app.config import config
from app.reasoning.errors import ProviderUnavailableError
from app.reasoning.explainer import _provider

app = FastAPI(title="Resolution AI — reasoning sidecar", version="0.1.0")
app.include_router(router)


@app.exception_handler(ProviderUnavailableError)
async def _provider_unavailable(request: Request, exc: ProviderUnavailableError) -> JSONResponse:
    # A model/provider failure is not a server bug — report it as 503 so the core
    # degrades the run to human review rather than treating it as fatal (ADR-0006).
    return JSONResponse(status_code=503, content={"detail": str(exc)})


@app.get("/health")
async def health() -> dict[str, str]:
    # Report the active provider/model so the core (and Settings UI) can show
    # exactly which model is reasoning — part of the swappable-provider story.
    return {"status": "ok", "provider": _provider.name, "model": config.llm_model}
