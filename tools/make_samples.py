import os

SAMPLES = {
    "press-release-q3.md": """# For Immediate Release

Acme Cloud announces general availability of its new edge caching tier.
The feature is available to all customers starting today at no additional cost.

Press contact: press@acme.example
This document is approved for public distribution.
""",
    "engineering-notes.md": """# Internal: Service Architecture Notes

Do not distribute outside the engineering org.

The billing service talks to the ledger over an internal gRPC endpoint at
ledger.internal.acme:8443. Deploys go out through the staging pipeline first.
On-call runbook lives in the internal wiki.

Tagged: internal-only
""",
    "customer-invoice-4471.txt": """ACME CLOUD INVOICE 4471
Bill to: Jordan Rivera
Email: jordan.rivera@example.com
Phone: (415) 555-0198
Card on file: 4111 1111 1111 1111  exp 08/29
Amount due: 2,480.00 USD

CONFIDENTIAL: contains customer billing details.
""",
    "payroll-march.csv": """employee,role,ssn,base_salary
Dana Lee,Staff Engineer,412-55-0134,168000
Sam Okafor,Product Manager,509-22-7781,155000
Priya Nair,Designer,601-44-9920,132000

CONFIDENTIAL - HR restricted. Do not share.
""",
    "patient-record-882.txt": """PATIENT HEALTH RECORD 882
Name: Alex Morgan
DOB: 1987-03-14
MRN: 00993211
Diagnosis: Type 2 diabetes, managed with metformin.
Insurance ID: BCBS-77120945

REGULATED: Protected Health Information under HIPAA.
""",
    "loan-application-33.txt": """MORTGAGE LOAN APPLICATION 33
Applicant: Chris Vaughn
SSN: 233-91-0047
Annual income: 142,000 USD
Bank account: 000123456789 routing 021000021
Credit score: 726

REGULATED: subject to GLBA financial privacy rules.
""",
}


def main():
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    out = os.path.join(here, "samples")
    os.makedirs(out, exist_ok=True)
    for name, body in SAMPLES.items():
        with open(os.path.join(out, name), "w", encoding="utf-8") as f:
            f.write(body)
    print(f"Wrote {len(SAMPLES)} sample files to {out}")
    for name in SAMPLES:
        print(f"  {name}")


if __name__ == "__main__":
    main()