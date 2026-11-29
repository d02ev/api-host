from api_host.core.database import get_supabase_client
from api_host.modules.resume.repositories.resume_repository import ResumeRepository
from api_host.modules.resume.schemas import ResumeResponse

def test_resume_response_serialization():
    client = get_supabase_client()
    repository = ResumeRepository(client)
    resume_id = 1
    raw_data = repository.get_by_id(resume_id)
    
    assert raw_data is not None
    
    resume = ResumeResponse.model_validate(raw_data)
    result = resume.model_dump(by_alias=True)
            
    assert "name" in result
    assert "professionalSummary" in result
    assert "contact" in result
    assert "education" in result
    assert "experience" in result
    assert "project" in result
    assert "techStack" in result
    
    assert isinstance(result["experience"], list)
    assert isinstance(result["project"], list)
    
    assert "id" not in result
    assert "id" not in result["contact"]
    assert "id" not in result["education"]
    assert "id" not in result["techStack"]
    
    for experience in result["experience"]:
        assert experience["startDate"] is not None
        
        if experience["endDate"] is not None:
            assert isinstance(experience["endDate"], str)