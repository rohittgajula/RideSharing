

from kafka_config import KafkaEventProducer
import logging

logger = logging.getLogger(__name__)

class ProfileEventProducer:
    def __init__(self):
        self.producer = KafkaEventProducer()
    
    def profile_created(self, profile):
        """Send profile creation event"""
        event_data = {
            'event_type': 'profile_created',
            'profile_id': str(profile.id),
            'user_id': str(profile.user_id),
            'email': profile.email,
            'role': profile.role,
            'created_at': profile.created_at.isoformat(),
            'timestamp': profile.created_at.isoformat()
        }
        
        self.producer.send_event(
            topic='profile_events',
            event_data=event_data,
            key=str(profile.user_id)
        )
    
    def profile_rating_updated(self, profile):
        """Send profile rating update event"""
        event_data = {
            'event_type': 'profile_rating_updated',
            'profile_id': str(profile.id),
            'user_id': str(profile.user_id),
            'rating': profile.rating,
            'total_rides': profile.total_rides,
            'updated_at': profile.updated_at.isoformat(),
            'timestamp': profile.updated_at.isoformat()
        }
        
        self.producer.send_event(
            topic='profile_events',
            event_data=event_data,
            key=str(profile.user_id)
        )
        


        