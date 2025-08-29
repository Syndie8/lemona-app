from supabase import create_client, Client
import os
from .base import StorageBackend
from typing import BinaryIO

class SupabaseStorage(StorageBackend):
    def __init__(self):
        url = os.getenv("SUPABASE_URL")
        key = os.getenv("SUPABASE_SERVICE_ROLE")
        self.client: Client = create_client(url, key)
    
    async def upload(self, bucket: str, key: str, file: BinaryIO) -> str:
        response = self.client.storage.from_(bucket).upload(key, file)
        return f"{bucket}/{key}"
    
    async def get_signed_url(self, bucket: str, key: str, expires_in: int = 900) -> str:
        response = self.client.storage.from_(bucket).create_signed_url(key, expires_in)
        return response["signedURL"]
    
    async def delete(self, bucket: str, key: str) -> bool:
        response = self.client.storage.from_(bucket).remove([key])
        return len(response) > 0
