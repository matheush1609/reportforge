import csv
import time
from pathlib import Path

from app.models.report import Report, ReportCreate, ReportState
from app.storage.base import ReportRepository


class ReportNotFoundError(Exception):
    """Raised when a report does not exist."""


class ReportNotReadyError(Exception):
    """Raised when a report file is requested before completion."""


class ReportService:
    def __init__(
        self,
        repository: ReportRepository,
        reports_directory: Path | None = None,
        processing_delay_seconds: float = 0.25,
    ) -> None:
        self.repository = repository
        self.reports_directory = reports_directory or Path("reports")
        self.processing_delay_seconds = processing_delay_seconds

    def create_report(self, request: ReportCreate) -> Report:
        report = Report(parameters=request)
        return self.repository.create(report)

    def get_report(self, report_id: str) -> Report:
        report = self.repository.get(report_id)
        if report is None:
            raise ReportNotFoundError(f"Report '{report_id}' was not found.")
        return report

    def get_report_file(self, report_id: str) -> Path:
        report = self.get_report(report_id)
        if (
            report.status != ReportState.COMPLETED
            or report.file_path is None
            or not report.file_path.is_file()
        ):
            raise ReportNotReadyError(f"Report '{report_id}' is not ready for download.")
        return report.file_path

    def generate_report(self, report_id: str) -> None:
        try:
            self.repository.update(report_id, status=ReportState.PROCESSING, progress=10)

            for progress in (30, 60, 90):
                time.sleep(self.processing_delay_seconds)
                self.repository.update(report_id, progress=progress)

            self.reports_directory.mkdir(parents=True, exist_ok=True)
            file_path = self.reports_directory / f"{report_id}.csv"
            self._write_csv(file_path, report_id)
            self.repository.update(
                report_id,
                status=ReportState.COMPLETED,
                progress=100,
                file_path=file_path,
            )
        except Exception:
            self.repository.update(report_id, status=ReportState.FAILED)

    @staticmethod
    def _write_csv(file_path: Path, report_id: str) -> None:
        rows = [
            {"report_id": report_id, "item": "Example A", "value": 100},
            {"report_id": report_id, "item": "Example B", "value": 250},
            {"report_id": report_id, "item": "Example C", "value": 400},
        ]
        with file_path.open("w", newline="", encoding="utf-8") as csv_file:
            writer = csv.DictWriter(csv_file, fieldnames=["report_id", "item", "value"])
            writer.writeheader()
            writer.writerows(rows)
