from abc import ABC, abstractmethod
from pathlib import Path

from app.models.report import Report, ReportState


class ReportRepository(ABC):
    @abstractmethod
    def create(self, report: Report) -> Report:
        raise NotImplementedError

    @abstractmethod
    def get(self, report_id: str) -> Report | None:
        raise NotImplementedError

    @abstractmethod
    def update(
        self,
        report_id: str,
        *,
        status: ReportState | None = None,
        progress: int | None = None,
        file_path: Path | None = None,
    ) -> Report:
        raise NotImplementedError
