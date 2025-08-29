from abc import ABC, abstractmethod
from typing import BinaryIO, Optional

class StorageBackend(ABC):
    @abstractmethod
    async def upload(self, bucket: str, key: str, file: BinaryIO) -> str:
        """Upload file and return storage key"""
        pass
    
    @abstractmethod
    async def get_signed_url(self, bucket: str, key: str, expires_in: int = 900) -> str:
        """Get signed URL valid for expires_in seconds"""
        pass
    
    @abstractmethod
    async def delete(self, bucket: str, key: str) -> bool:
        """Delete file from storage"""
        pass
