MAX_RETRIES = 3


def retry_payment(payment_id: str, idempotency_key: str) -> list[dict]:
    """Create one event per attempt; callers must deduplicate by idempotency_key."""
    return [
        {"payment_id": payment_id, "idempotency_key": idempotency_key, "attempt": attempt}
        for attempt in range(1, MAX_RETRIES + 1)
    ]
