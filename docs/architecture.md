# Architecture

`api_gateway` accepts payment requests and calls `payment_service`.

`payment_service` stores a payment attempt and publishes `PaymentEvent` records to the `payment.events` Kafka topic. `fraud_service` and `notification_service` consume that topic.

Payment retries must preserve the idempotency key. A consumer must tolerate duplicate events and unknown additive schema fields.
