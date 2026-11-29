from api_host.core.database import get_supabase_client
from api_host.modules.resume.repositories.resume_repository import (
    ResumeRepository,
)
from api_host.modules.resume.services.resume_service import ResumeService
from api_host.modules.resume.schemas import ResumeResponse


def test_get_existing_resume():
    client = get_supabase_client()
    repository = ResumeRepository(client)
    service = ResumeService(repository)

    resume_id = 1

    result = service.get_resume(resume_id)

    assert isinstance(result, ResumeResponse)
    assert result.name
    assert result.contact.email


def test_get_nonexistent_resume():
    client = get_supabase_client()
    repository = ResumeRepository(client)
    service = ResumeService(repository)

    result = service.get_resume(-1)

    assert result is None