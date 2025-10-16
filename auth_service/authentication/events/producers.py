

from kafka_config import KafkaEventProducer
import logging

logging.getLogger(__name__)

class UserEventProducer:
    def __init__(self):
        self.producer = KafkaEventProducer()

    def user_registered(self, user):
        """ send user registered event """
        event_data = {
            'event_type': 'user_registered',
            'user_id': str(user.id),
            'email': user.email,
            'username': user.username,
            'first_name': user.first_name,
            'last_name': user.last_name,
            'role': user.role,
            'created_at': user.created_at.isoformat(),
            'timestamp': user.created_at.isoformat()
        }

        self.producer.send_event(
            topic='user_events',
            event_data=event_data,
            key=str(user.id)
        )

    def user_updated(self, user):
        """ send user update event"""
        event_data = {
            'event_type': 'user_updated',
            'user_id': str(user.id),
            'email': user.email,
            'username': user.username,
            'first_name': user.first_name,
            'last_name': user.last_name,
            'role': user.role,
            'is_active': user.is_active,
            'updated_at': user.updated_at.isoformat(),
            'timestamp': user.updated_at.isoformat()
        }
        
        self.producer.send_event(
            topic='user_events',
            event_data=event_data,
            key=str(user.id)
        )

