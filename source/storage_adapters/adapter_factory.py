from .s3_adapter import S3Adapter

def get_adapter(type: str, credentials: str = None):
    """Factory method to get the appropriate storage adapter based on the type."""
    if type == "s3":
        return S3Adapter(credentials)
    else:
        raise ValueError(f"Unknown adapter type: {type}")