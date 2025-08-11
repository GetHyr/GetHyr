from __future__ import annotations
import io
from typing import Tuple
import boto3
from django.conf import settings


def upload_bytes_to_s3(content: bytes, key: str, content_type: str = "application/octet-stream") -> str:
    s3 = boto3.client("s3", region_name=settings.AWS_S3_REGION_NAME,
                      aws_access_key_id=settings.AWS_ACCESS_KEY_ID,
                      aws_secret_access_key=settings.AWS_SECRET_ACCESS_KEY)
    bucket = settings.AWS_STORAGE_BUCKET_NAME
    s3.put_object(Bucket=bucket, Key=key, Body=content, ContentType=content_type)
    return key


def parse_resume(file_bytes: bytes, filename: str) -> dict:
    # Very simplified; real impl would detect and parse
    text = ""
    if filename.lower().endswith(".pdf"):
        from pdfminer.high_level import extract_text
        with io.BytesIO(file_bytes) as f:
            text = extract_text(f)
    elif filename.lower().endswith(".docx"):
        import docx
        with io.BytesIO(file_bytes) as f:
            doc = docx.Document(f)
            text = "\n".join(p.text for p in doc.paragraphs)
    else:
        text = file_bytes.decode(errors="ignore")

    # naive extraction stub
    return {"text": text}