

from django.core.management.base import BaseCommand
from kafka_config import KafkaEventConsumer
import logging

logger = logging.getLogger(__name__)

class Command(BaseCommand):
    help = 'Consume Kafka events for auth service'
    
    def handle(self, *args, **options):
        def message_handler(topic, message, key):
            # Handle any events that auth service needs to process
            logger.info(f"Auth service received event: {message}")
        
        consumer = KafkaEventConsumer(
            topics=['profile_events'],  # Listen to profile service events if needed
            group_id='auth_service_group'
        )
        
        self.stdout.write("Starting auth service event consumer...")
        consumer.consume_messages(message_handler)

        