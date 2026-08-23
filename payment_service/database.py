PAYMENTS: dict[str, dict] = {}


def save_attempt(payment_id: str, attempt: int) -> None:
    PAYMENTS[payment_id] = {"last_attempt": attempt}
