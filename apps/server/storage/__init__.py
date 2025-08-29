import os
from .base import StorageBackend
from .supabase_store import SupabaseStorage
from .s3_store import S3Storage

def get_storage() -> StorageBackend:
    backend = os.getenv("STORAGE_BACKEND", "supabase")
    if backend == "supabase":
        return SupabaseStorage()
    elif backend == "s3":
        return S3Storage()
    else:
        raise ValueError(f"Unknown storage backend: {backend}")
