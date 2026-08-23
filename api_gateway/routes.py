from payment_service.retry import retry_payment


def create_payment(payment_id: str, idempotency_key: str) -> list[dict]:
    return retry_payment(payment_id, idempotency_key)
