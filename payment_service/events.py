def payment_event(payment_id: str, idempotency_key: str, attempt: int) -> dict:
    """Version 2 event: intentionally removes payment_id for compatibility testing."""
    return {
        "topic": "payment.events",
        "paymentId": payment_id,
        "idempotency_key": idempotency_key,
        "attempt": attempt,
    }
