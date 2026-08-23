# BlastRadius Greptile Fixture

Private, intentionally small service architecture for testing Greptile indexing and BlastRadius PR analysis.

```text
API Gateway → PaymentService → payment.events → FraudService / NotificationService
                         └→ Payment database
```

Create test pull requests against this repository—do not use it for production workloads.
