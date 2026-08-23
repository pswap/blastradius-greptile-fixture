def payment_event(payment_id: str, idempotency_key: str, attempt: int) -> dict:
    return {
        "topic": "payment.events",
        "payment_id": payment_id,
        "paymentId": payment_id,
        "idempotency_key": idempotency_key,
        "attempt": attempt,
    }
