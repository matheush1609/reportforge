from typing import Annotated

from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException, status
from fastapi.responses import FileResponse

from app.models.report import ReportCreate, ReportCreated, ReportStatus
from app.services.report_service import ReportNotFoundError, ReportNotReadyError, ReportService
from app.storage.memory import report_repository

router = APIRouter(prefix="/reports", tags=["reports"])


def get_report_service() -> ReportService:
    return ReportService(repository=report_repository)


ReportServiceDependency = Annotated[ReportService, Depends(get_report_service)]


@router.post("", response_model=ReportCreated, status_code=status.HTTP_202_ACCEPTED)
def create_report(
    request: ReportCreate,
    background_tasks: BackgroundTasks,
    service: ReportServiceDependency,
) -> ReportCreated:
    report = service.create_report(request)
    background_tasks.add_task(service.generate_report, report.id)
    return ReportCreated(report_id=report.id, status=report.status)


@router.get("/{report_id}/status", response_model=ReportStatus)
def get_report_status(report_id: str, service: ReportServiceDependency) -> ReportStatus:
    try:
        report = service.get_report(report_id)
    except ReportNotFoundError as error:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(error)) from error

    return ReportStatus(status=report.status, progress=report.progress)


@router.get("/{report_id}/download", response_class=FileResponse)
def download_report(report_id: str, service: ReportServiceDependency) -> FileResponse:
    try:
        file_path = service.get_report_file(report_id)
    except ReportNotFoundError as error:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(error)) from error
    except ReportNotReadyError as error:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(error)) from error

    return FileResponse(
        path=file_path,
        media_type="text/csv",
        filename=f"report-{report_id}.csv",
    )
