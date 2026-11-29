from fastapi import APIRouter, Depends, HTTPException, status

from api_host.core.database import get_supabase_client
from api_host.modules.resume.repositories.resume_repository import (
    ResumeRepository,
)
from api_host.modules.resume.services.resume_service import ResumeService
from api_host.modules.resume.schemas import ResumeResponse
from api_host.core.security import require_api_key

router = APIRouter(tags=["resume"], dependencies=[Depends(require_api_key)])

def get_resume_service() -> ResumeService:
    client = get_supabase_client()
    repository = ResumeRepository(client)

    return ResumeService(repository)


@router.get(
    "/fetch/{resume_id}",
    response_model=ResumeResponse,
)
def fetch_resume(
    resume_id: int,
    service: ResumeService = Depends(get_resume_service),
) -> ResumeResponse:
    resume = service.get_resume(resume_id)

    if resume is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resume not found",
        )

    return resume