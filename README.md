# context-drift

S3 annotations let you attach mutable, queryable context to an object without touching its bytes. That is the feature. It is also the problem.

This repo demonstrates a security gap in Amazon S3 annotations: the context that governs how sensitive an object is can be rewritten by a principal who only looks like it can upload files, and because the object bytes never change, every integrity check passes.

## Same bytes, different label

A HIPAA patient record, classified `regulated`, then relabeled `public` with a single annotation write:

```
Target: patient-record-882.txt
  object ETag before : "f1f48ca4ab47402c49afa1433a50ae02"
  classification before: regulated
  --- annotation overwritten, object bytes untouched ---
  object ETag after  : "f1f48ca4ab47402c49afa1433a50ae02"
  classification after : public
```

Identical ETag. Flipped classification. If an agent or an access gate trusts the annotation, it now treats protected health information as public, and no object-integrity monitor will ever notice.

## The gap

Almost nobody writes `s3:PutObject` exactly. They write `s3:Put*`. And `s3:Put*` silently includes `s3:PutObjectAnnotation`. Proven with policy simulation:

```
Naive 's3:Put*' uploader policy:
  s3:PutObject           -> allowed
  s3:PutObjectAnnotation -> allowed   <-- the gap
Hardened policy:
  s3:PutObject           -> allowed   (uploads still work)
  s3:PutObjectAnnotation -> explicitDeny   (tampering blocked)
```

## What is here

```
guard/classify.py   rule-based classifier: bytes -> level
guard/annotate.py   read and write classification annotations (boto3)
guard/scan.py       upload, classify, and annotate every sample
guard/audit.py      detect drift by re-deriving truth from the bytes
attack/prove_gap.py simulate the s3:Put* privilege gap
attack/tamper.py    flip an annotation live, ETag unchanged
infra/              the naive policy, and the hardened fix
samples/            synthetic documents with real classification signal
```

## Quickstart

```
git clone https://github.com/mursalfk/context-drift.git
cd context-drift
py -3.13 -m venv .venv
source .venv/bin/activate        # Windows: source .venv/Scripts/activate
pip install boto3

cp guard/config.example.py guard/config.py   # then set your bucket and region
python tools/make_samples.py
python guard/scan.py
python attack/prove_gap.py
python attack/tamper.py
python guard/audit.py
```

This is a demo bucket and synthetic data. Nothing here is real PII. The bucket in `guard/config.py` is yours to set; that file is gitignored so no account details are published.

## The fix

Split the actions. Grant `s3:PutObject`, explicitly `Deny` `s3:PutObjectAnnotation` and `s3:DeleteObjectAnnotation` for principals that should only upload. Then audit for drift, because a Deny stops new tampering but does not tell you what was already changed.

## Limits

Drift detection here works only because the classifier is deterministic and the ground truth lives in the object bytes. For annotations carrying information that cannot be re-derived from the object, human context, external enrichment, you cannot re-check them this way. Querying annotations at scale with S3 Metadata annotation tables and Athena is future work.

## License

MIT. See `LICENSE`.