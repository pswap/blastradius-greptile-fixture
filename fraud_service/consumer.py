def consume_payment_event(event: dict) -> str:
    """Accept legacy snake_case and new camelCase payment identifiers."""
    payment_id = event.get("payment_id") or event["paymentId"]
    return f"fraud-check:{payment_id}:{event['idempotency_key']}"
