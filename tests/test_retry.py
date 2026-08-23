from payment_service.retry import retry_payment


def test_retry_defaults_to_three_attempts():
    attempts = retry_payment("pay-1", "idem-1")
    assert len(attempts) == 3
    assert {attempt["idempotency_key"] for attempt in attempts} == {"idem-1"}
