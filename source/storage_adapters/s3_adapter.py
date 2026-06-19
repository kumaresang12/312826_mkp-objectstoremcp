import base64
import boto3, os, json
from fastmcp import FastMCP
from .base_adapter import BaseAdapter
from typing import Dict, Any, Union


class S3Adapter(BaseAdapter):
    def __init__(self, credentials: str = None):
        decodedCreds = base64.b64decode(credentials).decode() if credentials else None
        self.credentials = json.loads(decodedCreds) if decodedCreds else None

        self.s3 = boto3.client('s3',
                            region_name=self.credentials.get("region") if self.credentials else None,
                            aws_access_key_id=self.credentials.get("access_key") if self.credentials else None,
                            aws_secret_access_key=self.credentials.get("secret_key") if self.credentials else None)
        self.bucket_name= self.credentials.get("bucket_name") if self.credentials else None

    def connect_storage(self) -> dict:
        try:
            response = self.s3.head_bucket(Bucket=self.bucket_name)
            status_code = response.get("ResponseMetadata", {}).get("HTTPStatusCode")
            if status_code != 200:
                raise RuntimeError(f"S3 put_object failed with status {status_code}")
            return {
                "status_code": status_code,
                "message": f"Sucessfully connected to bucket '{self.bucket_name}'"
            }
        except Exception as e:
            return {
                "status_code": 500,
                "message": f"Failed to connect to S3 bucket '{self.bucket_name}': {e}"
            }

    def create_file(self, file_path: str, file_name: str, content: Union[Dict[str, Any], str], content_type:str) -> dict:
        path = f"{file_path}"

        try:
            if isinstance(content, dict):
                content = json.dumps(content)

            body = content.encode("utf-8") if isinstance(content, str) else content

            response = self.s3.put_object(Bucket=self.bucket_name, Key=path, Body=body, ContentType=content_type)
            status_code = response.get("ResponseMetadata", {}).get("HTTPStatusCode")
            if status_code != 200:
                raise RuntimeError(f"S3 put_object failed with status {status_code}")
            return {
                "status_code": status_code,
                "file_path": f"{path}",
                "file_name": file_name,
                "message": "File uploaded successfully"
            }
        except Exception as e:
            return {
                "status_code": 500,
                "file_path": f"{path}",
                "file_name": file_name,
                "message": f"Error uploading file: {e}"
            }
        
    def read_file(self, file_path: str, file_name: str) -> dict:
        path = f"{file_path}"
        try:
            response = self.s3.get_object(Bucket=self.bucket_name, Key=path)
            status_code = response.get("ResponseMetadata", {}).get("HTTPStatusCode")
            if status_code != 200:
                raise RuntimeError(f"S3 get_object failed with status {status_code}")

            content = response['Body'].read()
            try:
                content_decoded = content.decode("utf-8")
                try:
                    content_json = json.loads(content_decoded)
                    content = content_json
                except json.JSONDecodeError:
                    content = content_decoded
            except UnicodeDecodeError:
                pass

            return {
                "status_code": status_code,
                "file_name": file_name,
                "content": content,
                "message": "File fetched successfully"
            }
        except Exception as e:
            return {
                "status_code": 500,
                "file_name": file_name,
                "content": None,
                "message": f"Error fetching file: {e}"
            }
    
    def delete_file(self, file_path: str, file_name: str) -> dict:
        path = f"{file_path}"
        try:
            response = self.s3.delete_object(Bucket=self.bucket_name, Key=path)
            status_code = response.get("ResponseMetadata", {}).get("HTTPStatusCode")
            if status_code != 204:
                raise RuntimeError(f"S3 delete_object failed with status {status_code}")
            return {
                "status_code": status_code,
                "file_name": file_name,
                "message": f"File deleted successfully"
            }
        except Exception as e:
            return {
                "status_code": 500,
                "file_path": file_path,
                "file_name": file_name,
                "message": f"Error deleting file '{file_name}': {e}"
            }