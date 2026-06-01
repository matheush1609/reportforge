from pathlib import Path

from fastapi.testclient import TestClient

from app.main import app
from app.models.report import ReportCreate
from app.routes.reports import get_report_service
from app.services.report_service import ReportService
from app.storage.memory import InMemoryReportRepository


def get_test_report_service(tmp_path: Path) -> ReportService:
    return ReportService(
        repository=InMemoryReportRepository(),
        reports_directory=tmp_path,
        processing_delay_seconds=0,
    )


def test_report_generation_and_download(tmp_path: Path) -> None:
    service = get_test_report_service(tmp_path)
    app.dependency_overrides[get_report_service] = lambda: service

    try:
        with TestClient(app) as client:
            create_response = client.post("/reports", json={"name": "monthly-sales"})
            report_id = create_response.json()["report_id"]

            assert create_response.status_code == 202
            assert create_response.json()["status"] == "pending"

            status_response = client.get(f"/reports/{report_id}/status")
            assert status_response.status_code == 200
            assert status_response.json() == {"status": "completed", "progress": 100}

            download_response = client.get(f"/reports/{report_id}/download")
            assert download_response.status_code == 200
            assert download_response.headers["content-type"].startswith("text/csv")
            assert "Example A" in download_response.text
    finally:
        app.dependency_overrides.clear()


def test_missing_report_returns_not_found() -> None:
    with TestClient(app) as client:
        response = client.get("/reports/does-not-exist/status")

    assert response.status_code == 404


def test_pending_report_cannot_be_downloaded(tmp_path: Path) -> None:
    service = get_test_report_service(tmp_path)
    report = service.create_report(ReportCreate(name="pending-report"))
    app.dependency_overrides[get_report_service] = lambda: service

    try:
        with TestClient(app) as client:
            response = client.get(f"/reports/{report.id}/download")
    finally:
        app.dependency_overrides.clear()

    assert response.status_code == 409


def test_missing_generated_file_cannot_be_downloaded(tmp_path: Path) -> None:
    service = get_test_report_service(tmp_path)
    report = service.create_report(ReportCreate(name="removed-file"))
    service.generate_report(report.id)
    generated_file = tmp_path / f"{report.id}.csv"
    generated_file.unlink()
    app.dependency_overrides[get_report_service] = lambda: service

    try:
        with TestClient(app) as client:
            response = client.get(f"/reports/{report.id}/download")
    finally:
        app.dependency_overrides.clear()

    assert response.status_code == 409


def test_health_check() -> None:
    with TestClient(app) as client:
        response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "service": "reportforge"}
