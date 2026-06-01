from pathlib import Path
from threading import Lock

from app.models.report import Report, ReportState
from app.storage.base import ReportRepository


class InMemoryReportRepository(ReportRepository):
    def __init__(self) -> None:
        self._reports: dict[str, Report] = {}
        self._lock = Lock()

    def create(self, report: Report) -> Report:
        with self._lock:
            self._reports[report.id] = report
            return report.model_copy(deep=True)

    def get(self, report_id: str) -> Report | None:
        with self._lock:
            report = self._reports.get(report_id)
            return report.model_copy(deep=True) if report else None

    def update(
        self,
        report_id: str,
        *,
        status: ReportState | None = None,
        progress: int | None = None,
        file_path: Path | None = None,
    ) -> Report:
        with self._lock:
            report = self._reports[report_id]
            updates: dict[str, object] = {}
            if status is not None:
                updates["status"] = status
            if progress is not None:
                updates["progress"] = progress
            if file_path is not None:
                updates["file_path"] = file_path

            updated_report = report.model_copy(update=updates)
            self._reports[report_id] = updated_report
            return updated_report.model_copy(deep=True)


report_repository = InMemoryReportRepository()
