from fraud_service.consumer import consume_payment_event


def test_fraud_consumer_accepts_legacy_and_new_payment_event_fields():
    assert consume_payment_event({"payment_id": "pay-1", "idempotency_key": "idem-1"}) == "fraud-check:pay-1:idem-1"
    assert consume_payment_event({"paymentId": "pay-1", "idempotency_key": "idem-1"}) == "fraud-check:pay-1:idem-1"
