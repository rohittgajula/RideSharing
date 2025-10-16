

from django.core.management.base import BaseCommand
from ...events.consumers import UserEventConsumer

class Command(BaseCommand):
    help = 'Consume Kafka events for profile service'
    
    def handle(self, *args, **options):
        consumer = UserEventConsumer()
        consumer.start_consuming()
        