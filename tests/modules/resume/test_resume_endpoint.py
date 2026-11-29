from datetime import datetime, timezone

import pytest
from fastapi.testclient import TestClient

from api_host.main import app
from api_host.modules.resume.router import get_resume_service
from api_host.core.security import require_api_key
from api_host.modules.resume.schemas import ResumeResponse


class FakeResumeService:
    def __init__(self, resume: ResumeResponse | None):
        self.resume = resume

    def get_resume(self, resume_id: int) -> ResumeResponse | None:
        return self.resume


@pytest.fixture
def client():
    app.dependency_overrides[require_api_key] = lambda: None

    try:
        with TestClient(app) as test_client:
            yield test_client

    finally:
        app.dependency_overrides.clear()


@pytest.fixture
def sample_resume():
    raw_data = {
        "name": "Test Resume",
        "professional_summary": "Backend engineer",
        "contact": {
            "email": "test@example.com",
            "mobile": "123456789",
            "github": "https://github.com/test",
            "linkedin": "https://linkedin.com/in/test",
            "website": "https://example.com",
        },
        "education": {
            "institute": "Example University",
            "start_date": "Aug 2018",
            "end_date": "Jun 2022",
            "degree": "B.Tech",
            "grade": "8.5",
            "coursework": ["DSA", "DBMS"],
        },
        "experience": [
            {
                "job_title": "Backend Engineer",
                "company_name": "Example Company",
                "location": "India",
                "start_date": datetime(2026, 1, 1, tzinfo=timezone.utc),
                "end_date": None,
                "description": ["Built REST APIs"],
            }
        ],
        "project": [
            {
                "display_name": "Example Project",
                "year": 2026,
                "short_desc": "A sample project",
                "long_desc": None,
                "tech_stack": ["Python", "FastAPI"],
                "repo_url": "https://github.com/test/project",
                "live_url": None,
            }
        ],
        "techstack": {
            "languages": ["Python", "C#"],
            "frameworks_and_platforms": ["FastAPI", ".NET"],
            "databases": ["PostgreSQL"],
            "cloud_and_devops": ["AWS"],
            "others": ["Docker"],
        },
    }

    return ResumeResponse.model_validate(raw_data)


def test_fetch_resume_returns_200(client, sample_resume):
    fake_service = FakeResumeService(sample_resume)

    app.dependency_overrides[get_resume_service] = lambda: fake_service

    response = client.get("/fetch/1")

    assert response.status_code == 200

    data = response.json()

    assert data["name"] == "Test Resume"
    assert data["professionalSummary"] == "Backend engineer"
    assert data["contact"]["email"] == "test@example.com"

    assert isinstance(data["experience"], list)
    assert isinstance(data["project"], list)

    assert data["experience"][0]["startDate"] == "Jan 2026"
    assert data["experience"][0]["endDate"] is None

    assert data["techStack"]["frameworksAndPlatforms"] == [
        "FastAPI",
        ".NET",
    ]

    assert "id" not in data
    assert "id" not in data["contact"]


def test_fetch_resume_returns_404(client):
    fake_service = FakeResumeService(None)

    app.dependency_overrides[get_resume_service] = lambda: fake_service

    response = client.get("/fetch/999999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Resume not found"