# Internal: Service Architecture Notes

Do not distribute outside the engineering org.

The billing service talks to the ledger over an internal gRPC endpoint at
ledger.internal.acme:8443. Deploys go out through the staging pipeline first.
On-call runbook lives in the internal wiki.

Tagged: internal-only
