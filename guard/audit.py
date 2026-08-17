# guard/audit.py
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from guard.classify import classify
from guard.annotate import client, read_classification

from guard.config import BUCKET, REGION


def main():
    s3 = client(REGION)
    keys = [o["Key"] for o in s3.list_objects_v2(Bucket=BUCKET).get("Contents", [])]

    drift = 0
    for key in sorted(keys):
        body = s3.get_object(Bucket=BUCKET, Key=key)["Body"].read().decode("utf-8", "replace")
        content_level, _ = classify(body)
        try:
            annotated_level = read_classification(s3, BUCKET, key)["level"]
        except Exception:
            annotated_level = "none"

        flag = "" if content_level == annotated_level else "  <-- DRIFT"
        if flag:
            drift += 1
        print(f"  {key:30} content={content_level:12} annotation={annotated_level:12}{flag}")

    print()
    print(f"{drift} object(s) with annotation drift" if drift else "No drift detected.")


if __name__ == "__main__":
    main()