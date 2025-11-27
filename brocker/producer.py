from confluent_kafka import Producer

import json


def raport_delivery(err, msg):
    if err is not None:
        print(f"Message delivery failed: {err}")
    else:
        print(f"Message delivered to {msg.topic()} [{msg.partition()}]")


def produce(message: str, topic: str):
    producer = Producer(
        {"bootstrap.servers": "kafka:9092"}
    )

    message_dict = {"message": message}

    encoded_message = json.dumps(message_dict).encode("utf-8")

    producer.produce(
        topic, 
        encoded_message,
        callback=raport_delivery
    )
    producer.flush()