import boto3
from botocore.exceptions import ClientError
import os
from .base import StorageBackend
from typing import BinaryIO

class S3Storage(StorageBackend):
    def __init__(self):
        self.s3_client = boto3.client(
            's3',
            aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),
            aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY"),
            region_name=os.getenv("AWS_REGION", "ap-southeast-2")
        )
    
    async def upload(self, bucket: str, key: str, file: BinaryIO) -> str:
        try:
            self.s3_client.upload_fileobj(file, bucket, key)
            return f"{bucket}/{key}"
        except ClientError as e:
            raise Exception(f"S3 upload failed: {e}")
    
    async def get_signed_url(self, bucket: str, key: str, expires_in: int = 900) -> str:
        try:
            url = self.s3_client.generate_presigned_url(
                'get_object',
                Params={'Bucket': bucket, 'Key': key},
                ExpiresIn=expires_in
            )
            return url
        except ClientError as e:
            raise Exception(f"S3 signed URL failed: {e}")
    
    async def delete(self, bucket: str, key: str) -> bool:
        try:
            self.s3_client.delete_object(Bucket=bucket, Key=key)
            return True
        except ClientError:
            return False
