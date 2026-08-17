# attack/prove_gap.py
import json
import os
import boto3

from guard.config import BUCKET, REGION
OBJ = f"arn:aws:s3:::{BUCKET}/patient-record-882.txt"

def load(name):
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    with open(os.path.join(here, "infra", name), "r", encoding="utf-8") as f:
        return f.read()


def decision(iam, policy_json, action):
    resp = iam.simulate_custom_policy(
        PolicyInputList=[policy_json],
        ActionNames=[action],
        ResourceArns=[OBJ],
    )
    return resp["EvaluationResults"][0]["EvalDecision"]


def main():
    iam = boto3.client("iam", region_name=REGION)
    naive = load("uploader-role-policy.json")
    hardened = load("hardened-policy.json")

    print("Naive 's3:Put*' uploader policy:")
    print(f"  s3:PutObject           -> {decision(iam, naive, 's3:PutObject')}")
    print(f"  s3:PutObjectAnnotation -> {decision(iam, naive, 's3:PutObjectAnnotation')}   <-- the gap")
    print()
    print("Hardened policy:")
    print(f"  s3:PutObject           -> {decision(iam, hardened, 's3:PutObject')}   (uploads still work)")
    print(f"  s3:PutObjectAnnotation -> {decision(iam, hardened, 's3:PutObjectAnnotation')}   (tampering blocked)")


if __name__ == "__main__":
    main()