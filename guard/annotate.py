# guard/annotate.py
import json
import boto3


def client(region):
    return boto3.client("s3", region_name=region)


def write_classification(s3, bucket, key, level, reasons):
    payload = json.dumps({
        "level": level,
        "reasons": reasons,
        "source": "annotation-guard",
    }).encode("utf-8")
    resp = s3.put_object_annotation(
        Bucket=bucket,
        Key=key,
        AnnotationName="classification",
        AnnotationPayload=payload,
    )
    return resp.get("ResponseMetadata", {}).get("HTTPStatusCode")


def read_classification(s3, bucket, key):
    resp = s3.get_object_annotation(
        Bucket=bucket,
        Key=key,
        AnnotationName="classification",
    )
    payload = resp.get("AnnotationPayload")
    raw = payload.read() if hasattr(payload, "read") else payload
    return json.loads(raw)