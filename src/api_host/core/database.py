from supabase import Client
from api_host.core.config import get_settings

def get_database_client() -> Client:
    settings = get_settings()
    db_client = Client(
            settings.supabase_url, settings.supabase_service_role_key
    )
    
    return db_client