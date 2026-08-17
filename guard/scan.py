# guard/scan.py
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from guard.classify import classify_file
from guard.annotate import client, write_classification, read_classification

from guard.config import BUCKET, REGION


def main():
    s3 = client(REGION)
    samples_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "samples")

    for name in sorted(os.listdir(samples_dir)):
        path = os.path.join(samples_dir, name)
        result = classify_file(path)

        s3.upload_file(path, BUCKET, name)
        code = write_classification(s3, BUCKET, name, result["level"], result["reasons"])
        back = read_classification(s3, BUCKET, name)

        print(f"  {result['level']:12} {name:30} put={code} verified={back['level']}")


if __name__ == "__main__":
    main()