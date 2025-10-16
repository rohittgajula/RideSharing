

from prometheus_client import Counter, Histogram, Gauge, start_http_server
import time
import logging

logger = logging.getLogger(__name__)

class ConsumerMetrics:
    def __init__(self, service_name):
        self.service_name = service_name
        
        # Message processing metrics
        self.messages_processed = Counter(
            'kafka_consumer_messages_processed_total',
            'Total number of messages processed',
            ['service', 'topic', 'status']
        )
        
        self.processing_time = Histogram(
            'kafka_consumer_message_processing_seconds',
            'Time spent processing messages',
            ['service', 'topic']
        )
        
        self.consumer_lag = Gauge(
            'kafka_consumer_lag',
            'Consumer lag per topic partition',
            ['service', 'topic', 'partition']
        )
        
        self.active_consumers = Gauge(
            'kafka_active_consumers',
            'Number of active consumer instances',
            ['service']
        )
        
        self.connection_errors = Counter(
            'kafka_consumer_connection_errors_total',
            'Total connection errors',
            ['service']
        )
        
        # Database operation metrics
        self.db_operations = Counter(
            'consumer_database_operations_total',
            'Total database operations from consumer',
            ['service', 'operation', 'status']
        )
        
        self.db_operation_time = Histogram(
            'consumer_database_operation_seconds',
            'Time spent on database operations',
            ['service', 'operation']
        )

    def record_message_processed(self, topic, status='success'):
        self.messages_processed.labels(
            service=self.service_name,
            topic=topic,
            status=status
        ).inc()

    def record_processing_time(self, topic, duration):
        self.processing_time.labels(
            service=self.service_name,
            topic=topic
        ).observe(duration)

    def set_consumer_lag(self, topic, partition, lag):
        self.consumer_lag.labels(
            service=self.service_name,
            topic=topic,
            partition=str(partition)
        ).set(lag)

    def set_active_consumers(self, count):
        self.active_consumers.labels(service=self.service_name).set(count)

    def record_connection_error(self):
        self.connection_errors.labels(service=self.service_name).inc()

    def record_db_operation(self, operation, status='success', duration=None):
        self.db_operations.labels(
            service=self.service_name,
            operation=operation,
            status=status
        ).inc()
        
        if duration:
            self.db_operation_time.labels(
                service=self.service_name,
                operation=operation
            ).observe(duration)