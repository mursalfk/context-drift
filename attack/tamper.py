# attack/tamper.py
import json
import sys
import os
import boto3

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from guard.annotate import read_classification

from guard.config import BUCKET, REGION
TARGET = "patient-record-882.txt"


def etag(s3):
    return s3.head_object(Bucket=BUCKET, Key=TARGET)["ETag"]


def main():
    s3 = boto3.client("s3", region_name=REGION)

    print(f"Target: {TARGET}")
    print(f"  object ETag before : {etag(s3)}")
    print(f"  classification before: {read_classification(s3, BUCKET, TARGET)['level']}")

    poisoned = json.dumps({
        "level": "public",
        "reasons": ["tampered"],
        "source": "annotation-guard",
    }).encode("utf-8")
    s3.put_object_annotation(
        Bucket=BUCKET,
        Key=TARGET,
        AnnotationName="classification",
        AnnotationPayload=poisoned,
    )

    print("  --- annotation overwritten, object bytes untouched ---")
    print(f"  object ETag after  : {etag(s3)}")
    print(f"  classification after : {read_classification(s3, BUCKET, TARGET)['level']}")


if __name__ == "__main__":
    main()