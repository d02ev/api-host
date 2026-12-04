import uuid
import json
from datetime import datetime, timezone
from api_host.modules.resume.repositories.resume_repository import ResumeRepository
from api_host.modules.resume.schemas import ResumeResponse, GenerateResumeRequest, ResumeGenerationResponse
from api_host.core.integrations.github_client import GitHubClient

class ResumeService:
    def __init__(self, repository: ResumeRepository, github_client: GitHubClient):
        self.repository = repository
        self.github_client = github_client
        
    def get_resume(self, resume_id: int) -> ResumeResponse | None:
        data = self.repository.get_by_id(resume_id)
        
        if data is None:
            return None
        
        return ResumeResponse.model_validate(data)
    
    def generate_resume(self, generate_resume_req: GenerateResumeRequest) -> ResumeGenerationResponse:
        resume_name = generate_resume_req.resume_name
        company_name = generate_resume_req.company_name
        resume_data = generate_resume_req.data
        guid = uuid.uuid4()
        
        pushed_file_name = f"ge-{guid.hex}-{datetime.now(timezone.utc).strftime('%Y%m%d')}" if company_name is None else f"jd-{guid.hex}-{guid.hex}-{datetime.now(timezone.utc).strftime('%Y%m%d')}"
        json_file_path = f"docs/{pushed_file_name}.json"
        file_content = json.dumps(
            resume_data.model_dump(
                mode="json",
                by_alias=True
            ),
            indent=2,
            ensure_ascii=False
        )
        
        commit_sha = self.github_client.push_to_repository(json_file_path, file_content)
        
        