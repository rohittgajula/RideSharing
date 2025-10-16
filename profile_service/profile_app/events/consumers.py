

from kafka_config import KafkaEventConsumer
from ..models import Profile
import logging

logger = logging.getLogger(__name__)

class UserEventConsumer:
    def __init__(self):
        self.consumer = KafkaEventConsumer(
            topics=['user_events'],
            group_id='profile_service_group'
        )
    
    def handle_message(self, topic, message, key):
        """Handle incoming user events"""
        event_type = message.get('event_type')
        
        if event_type == 'user_registered':
            self._handle_user_registered(message)
        elif event_type == 'user_updated':
            self._handle_user_updated(message)
        else:
            logger.warning(f"Unknown event type: {event_type}")
    
    def _handle_user_registered(self, event_data):
        """Create profile when user registers"""
        try:
            # Check if profile already exists
            if Profile.objects.filter(user_id=event_data['user_id']).exists():
                logger.warning(f"Profile already exists for user {event_data['user_id']}")
                return
            
            # Create new profile
            profile = Profile.objects.create(
                user_id=event_data['user_id'],
                first_name=event_data['first_name'],
                last_name=event_data.get('last_name', ''),
                email=event_data['email'],
                role=event_data['role']
            )
            
            logger.info(f"Created profile for user {profile.user_id}")
            
        except Exception as e:
            logger.error(f"Error creating profile: {e}")
            # In production, you might want to retry or send to dead letter queue
    
    def _handle_user_updated(self, event_data):
        """Update profile when user is updated"""
        try:
            profile = Profile.objects.get(user_id=event_data['user_id'])
            
            # Update profile fields
            profile.first_name = event_data['first_name']
            profile.last_name = event_data.get('last_name', '')
            profile.email = event_data['email']
            profile.role = event_data['role']
            profile.save()
            
            logger.info(f"Updated profile for user {profile.user_id}")
            
        except Profile.DoesNotExist:
            logger.error(f"Profile not found for user {event_data['user_id']}")
        except Exception as e:
            logger.error(f"Error updating profile: {e}")
    
    def start_consuming(self):
        """Start consuming messages"""
        logger.info("Starting profile service event consumer...")
        self.consumer.consume_messages(self.handle_message)

        