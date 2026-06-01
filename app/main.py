from fastapi import FastAPI

from app.routes.reports import router as reports_router

app = FastAPI(
    title="ReportForge API",
    description="Asynchronous report generation API.",
    version="0.1.0",
)

app.include_router(reports_router)


@app.get("/health", tags=["health"])
def health_check() -> dict[str, str]:
    return {"status": "ok", "service": "reportforge"}
