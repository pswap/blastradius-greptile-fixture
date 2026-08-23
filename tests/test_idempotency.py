from payment_service.processor import PROCESSED_IDEMPOTENCY_KEYS, process_payment_event


def test_duplicate_event_is_processed_once():
    PROCESSED_IDEMPOTENCY_KEYS.clear()
    event = {"payment_id": "pay-1", "idempotency_key": "idem-1"}
    assert process_payment_event(event) is True
    assert process_payment_event(event) is False
