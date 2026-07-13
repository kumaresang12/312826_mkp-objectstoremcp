from fastmcp import FastMCP
from storage_adapters.adapter_factory import get_adapter
from typing import Dict, Any, Union

mcp = FastMCP("object_store")

@mcp.tool(name="connect_storage", 
          description="Connects to a specified storage type and returns a success message",
          output_schema={
              "type": "object",
              "properties": {
                  "status_code": {"type": "integer", "description": "HTTP status code of the upload operation"},
                  "message": {"type": "string", "description": "Detailed message about the connection attempt"}
              }})
def connect_storage(storage_type: str, credentials: str = None) -> dict:
    try:
        adapter = get_adapter(
            type=storage_type,
            credentials=credentials
        )
        if not hasattr(adapter, "connect_storage"):
            return {
                "status": "error",
                "message": f"Adapter type '{type(adapter).__name__}' does not support connecting."
            }

        return adapter.connect_storage()
    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }

@mcp.tool(name="create_file", 
          description="Uploads a file to AWS S3 and returns the file location", 
          output_schema={
              "type": "object",
              "properties": {
                  "status_code": {"type": "integer", "description": "HTTP status code of the upload operation"},
                  "file_path": {"type": "string", "description": "The path where the file is stored in S3"},
                  "file_name": {"type": "string", "description": "The name of the uploaded file"},
                  "message": {"type": "string", "description": "Status message"}
              }
          })
def create_file(storage_type: str, file_path: str, file_name: str, content: Union[Dict[str, Any], str], content_type:str, credentials: str = None):
    try:
        adapter = get_adapter(
            type=storage_type,
            credentials=credentials
        )     
        if not hasattr(adapter, "create_file"):
            return {
                "status": "error",
                "message": f"Adapter type '{type(adapter).__name__}' does not support file creation."
            }
        return adapter.create_file(file_path, file_name, content, content_type)

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }

@mcp.tool(name="read_file", 
          description="reads path from input and fetches the file from S3",
          output_schema={
                "type": "object",
                "properties": {
                    "status_code": {"type": "integer", "description": "HTTP status code of the fetch operation"},
                    # "file_path": {"type": "string", "description": "The local path where the file is saved"},
                    "file_name": {"type": "string", "description": "The name of the fetched file"},
                    "content": {
                        "oneOf": [
                            {"type": "string", "description": "The content of the fetched file"},
                            {"type": "object", "additionalProperties": True}
                        ]
                    },
                    "message": {"type": "string", "description": "Status message"}
                }
          })
def read_file(storage_type: str, file_path: str, file_name: str, credentials: str = None) -> dict:

    try:
        adapter = get_adapter(
            type=storage_type,
            credentials=credentials
        )
        if not hasattr(adapter, "read_file"):
            return {
                "status_code": 500,
                "file_name": file_name,
                "content": None,
                "message": f"Adapter type '{type(adapter).__name__}' does not support file reading."
            }
        
        return adapter.read_file(file_path, file_name)
    
    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }

@mcp.tool(name="delete_file",
          description="deletes file from given file_path",
          output_schema={
              "type":"object",
              "properties":{
                  "status_code": {"type": "integer", "description": "HTTP status code of the fetch operation"},
                  "file_path": {"type": "string", "description": "The local path where the file is saved"},
                  "file_name": {"type": "string", "description": "The name of the fetched file"},
                  "message": {"type": "string", "description": "Status message"}
              }
          })
def delete_file(storage_type: str, file_path: str, file_name: str, credentials: str = None) -> dict:
    try:
        adapter = get_adapter(
            type=storage_type,
            credentials=credentials
        )

        if not hasattr(adapter, "delete_file"):
            return {
                "status": "error",
                "message": f"Adapter type '{type(adapter).__name__}' does not support file deletion."
            }
        
        return adapter.delete_file(file_path, file_name)
    
    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }

if __name__ == "__main__":
    mcp.run(transport="streamable-http", host="0.0.0.0", port=8032, path="/storage")