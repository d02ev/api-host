from api_host.modules.resume.repositories.resume_repository import ResumeRepository
from api_host.modules.resume.schemas import ResumeResponse

class ResumeService:
    def __init__(self, repository: ResumeRepository):
        self.repository = repository
        
    def get_resume(self, resume_id: int) -> ResumeResponse | None:
        data = self.repository.get_by_id(resume_id)
        
        if data is None:
            return None
        
        return ResumeResponse.model_validate(data)