import json

from postgrest import ReturnMethod
from api_host.core.database import get_database_client


class ResumeRepository:
    def __init__(self):
        self.database = get_database_client()

    def get_by_id(self, resume_id: int) -> dict | None:
        response = (
            self.database.from_("resume")
            .select("""
                        name,
                        professional_summary,
                        contact(email, mobile, github, linkedin, website),
                        education(institute, start_date, end_date, degree, grade, coursework),
                        experience(job_title, company_name, location, start_date, end_date, description, is_deleted),
                        project(display_name, year, short_desc, long_desc, tech_stack, repo_url, live_url, sorter, is_deleted),
                        techstack(languages, frameworks_and_platforms, databases, cloud_and_devops, others)     
                """)
            .eq("id", resume_id)
            .eq("experience.is_deleted", False)
            .eq("project.is_deleted", False)
            .execute()
        )

        return None if not response.data else response.data[0]

    def insert_compilation_job_status(self, json_file_name: str, company_name: str | None = None) -> int:
        request_body = { "status": "pending", "json_file_name": json_file_name, "company_name": company_name, "mode": 0 if company_name is not None else 1 }
        new_compilation_job_entry = self.database.from_("resume_job").insert(json.dump(request_body), returning=ReturnMethod.representation)