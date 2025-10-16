

import os
from kafka import KafkaProducer, KafkaConsumer
import json
import logging

logger = logging.getLogger(__name__)

KAFKA_BOOTSTRAP_SERVERS = os.getenv('KAFKA_BOOTSTRAP_SERVERS', 'kafka:9092')


class KafkaEventProducer:
    def __init__(self):
        self.producer = KafkaProducer(
            bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,
            value_serializer=lambda v: json.dumps(v).encode('utf-8'),
            key_serializer=lambda k: k.encode('utf-8') if k else None,
            acks='all',  # Wait for all replicas to acknowledge
            retries=3,
            retry_backoff_ms=1000,
        )

    def send_event(self, topic, event_data, key=None):
        try:
            future = self.producer.send(topic, value=event_data, key=key)
            self.producer.flush()  # Ensure message is sent
            logger.info(f"Event sent to topic '{topic}': {event_data}")
            return future
        except Exception as e:
            logger.error(f"Failed to send event to topic '{topic}': {e}")
            raise

    def close(self):
        self.producer.close()


class KafkaEventConsumer:
    def __init__(self, topics, group_id):
        self.consumer = KafkaConsumer(
            *topics,
            bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,
            group_id=group_id,
            value_deserializer=lambda m: json.loads(m.decode('utf-8')),
            key_deserializer=lambda k: k.decode('utf-8') if k else None,
            auto_offset_reset='earliest',
            enable_auto_commit=True,
            auto_commit_interval_ms=1000,
        )
    
    def consume_messages(self, message_handler):
        try:
            for message in self.consumer:
                try:
                    logger.info(f"Received message from topic '{message.topic}': {message.value}")
                    message_handler(message.topic, message.value, message.key)
                except Exception as e:
                    logger.error(f"Error processing message: {e}")
                    # In production, you might want to send to dead letter queue
        except KeyboardInterrupt:
            logger.info("Consumer interrupted")
        finally:
            self.consumer.close()


