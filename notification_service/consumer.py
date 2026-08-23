def consume_payment_event(event: dict) -> str:
    return f"payment-notification:{event['payment_id']}"
