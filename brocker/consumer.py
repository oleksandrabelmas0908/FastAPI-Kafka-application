from confluent_kafka import Consumer, OFFSET_BEGINNING

import json
import logging


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


# def on_assign(consumer: Consumer, partitions: list):
#     """Reset to beginning when partitions are assigned"""
#     for partition in partitions:
#         partition.offset = OFFSET_BEGINNING
#     consumer.assign(partitions)
#     logger.info(f"Assigned partitions: {partitions}")


def get_messages(topic: str, group_id: str):
    consumer_conf = {
        'bootstrap.servers': 'kafka:9092',
        'group.id': group_id,
        'auto.offset.reset': 'earliest',
    }
    
    consumer = Consumer(consumer_conf)
    consumer.subscribe([topic])
    logger.info(f"consumer assignes: {consumer.assignment()}")
    
    messages = []
    try:
        counter = 0
        while True:

            msg = consumer.poll(0.1)

            if msg is None:
                if consumer.assignment() != []: 
                    counter += 1
                    logger.info(f"No message received yet {counter}/3")
                else:
                    logger.info("Waiting for assignment...")
                if counter >= 3:
                    logger.info("No more messages to consume.")
                    break
                continue

            if msg.error():
                logger.error(f"Consumer error: {msg.error()}")
                continue  

            message = json.loads(msg.value().decode('utf-8'))
            logger.info(f"Consumed message: {message}")
            messages.append(message)
    
    except Exception as e:
        logger.error(f"Exception: {e}")

    finally:
        consumer.close()

    return messages