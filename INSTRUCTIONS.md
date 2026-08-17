# context-drift setup

A demonstration of annotation tampering in Amazon S3, and how to detect and prevent it.

## Prerequisites

- Python 3.10 or newer
- AWS CLI configured with credentials (`aws sts get-caller-identity` works)
- An S3 bucket in a region where annotations are available (tested in eu-west-3)
- The following IAM actions on your identity: `s3:CreateBucket`, `s3:PutObject`, `s3:GetObject`, `s3:ListBucket`, `s3:PutObjectAnnotation`, `s3:GetObjectAnnotation`, `s3:ListObjectAnnotations`, `s3:DeleteObjectAnnotation`, `iam:SimulateCustomPolicy`

## Setup

```
py -3.13 -m venv .venv
source .venv/bin/activate        # Windows: source .venv/Scripts/activate
pip install boto3

cp guard/config.example.py guard/config.py
```

Edit `guard/config.py` and set `BUCKET` to your demo bucket and `REGION` to its region. This file is gitignored so your account details are never published.

## Run the demo

```
python tools/make_samples.py     # generate synthetic documents
python guard/scan.py             # upload, classify, annotate
python attack/prove_gap.py       # simulate the s3:Put* privilege gap
python attack/tamper.py          # flip an annotation, ETag unchanged
python guard/audit.py            # detect the drift
```

Re-run `python guard/scan.py` at any time to reset all annotations to their correct values.

## The policies

`infra/uploader-role-policy.json` is the naive policy that looks like it only grants uploads. `infra/hardened-policy.json` is the fix: it grants `s3:PutObject` but explicitly denies annotation writes. Replace `YOUR-DEMO-BUCKET` in both with your bucket name if you attach them to a real principal.

## A note on the CLI

The AWS CLI on Windows rejects the streaming-blob `--annotation-payload` parameter with a path error. This project uses boto3, which takes the payload as raw bytes and avoids the issue entirely.