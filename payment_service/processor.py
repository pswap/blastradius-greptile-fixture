PROCESSED_IDEMPOTENCY_KEYS: set[str] = set()


def process_payment_event(event: dict) -> bool:
    """Returns False for a repeated event with the same idempotency key."""
    key = event["idempotency_key"]
    if key in PROCESSED_IDEMPOTENCY_KEYS:
        return False
    PROCESSED_IDEMPOTENCY_KEYS.add(key)
    return True
