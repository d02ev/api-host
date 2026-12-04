from github import Auth, Github, GithubException
from api_host.core.config import Settings

class GitHubClient:
    def __init__(self) -> None:
        self._settings = Settings()
        self._github = Github(Auth.Token(self._settings.github_pat))
        self._repo = self._github.get_repo(f"{self._settings.github_owner}/{self._settings.github_repo}")
        
        
    def init_workflow(self, record_id: str, compiled_file_name: str, pushed_file_name: str) -> None:
        workflow = self._repo.get_workflow(self._settings.github_workflow_file_path)
        success = workflow.create_dispatch(
            ref="master",
            inputs=[
                { "record_id": record_id },
                { "resume_name": compiled_file_name },
                { "json_file_path": f"docs/{pushed_file_name}.json" }
            ],
            throw=True
        )
        
        if not success:
            raise RuntimeError(f"Failed to dispatch workflow: {self._settings.github_workflow_file_path}")
        
    
    def push_to_repository(self, file_path: str, file_content: str) -> str:
        result = self._repo.create_file(
            path=file_path,
            message=f"add: {file_path}",
            content=file_content,
            branch="master"
        )
        
        return result["commit"].sha
        
    def close(self) -> None:
        self._github.close()