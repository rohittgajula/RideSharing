from django.shortcuts import render

from django.contrib.auth import get_user_model
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from .events.producers import UserEventProducer

User = get_user_model()

import logging
logging.getLogger(__name__)

@api_view(['POST'])
@permission_classes([AllowAny])
def register_user(request):
    try:
        # Create user
        user = User.objects.create_user(
            email=request.data['email'],
            password=request.data['password'],
            username=request.data['username'],
            first_name=request.data['first_name'],
            last_name=request.data.get('last_name', ''),
            role=request.data.get('role', 'rider')
        )
        logging.info("user created")
        
        # Send event
        producer = UserEventProducer()
        producer.user_registered(user)
        logging.info("user creation event sent sucessfully")
        
        return Response({
            'message': 'User registered successfully',
            'user_id': str(user.id)
        }, status=status.HTTP_201_CREATED)
        
    except Exception as e:
        return Response({
            'error': str(e)
        }, status=status.HTTP_400_BAD_REQUEST)
    


