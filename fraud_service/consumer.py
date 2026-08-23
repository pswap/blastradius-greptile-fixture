def consume_payment_event(event: dict) -> str:
    """Fraud processing relies on payment_id and idempotency_key."""
    return f"fraud-check:{event['payment_id']}:{event['idempotency_key']}"
