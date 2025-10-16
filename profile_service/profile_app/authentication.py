
import jwt
from rest_framework import authentication, exceptions
from django.conf import settings

import logging

logger = logging.getLogger('profile_service')


class SharedJWTAuthentication(authentication.BaseAuthentication):
    
    def authenticate(self, request):
        logging.info("Entered authentication method.")
        auth_header = request.headers.get("Authorization")

        if not auth_header or not auth_header.startswith("Bearer", ):
            return None
        
        token = auth_header.split(" ")[1]

        try:
            payload = jwt.decode(
                token,
                settings.SIMPLE_JWT['JWT_SIGNING_KEY'],
                algorithms=[settings.SIMPLE_JWT['ALGORITHM']]
            )
        except jwt.ExpiredSignatureError:
            raise exceptions.AuthenticationFailed("token has expired")
        except jwt.InvalidTokenError:
            raise exceptions.AuthenticationFailed("invalid token")
        
        user_id = payload.get('user_id')
        email = payload.get('email')

        if not user_id:
            raise exceptions.AuthenticationFailed('invalid payload')
        
        # You could load user info from DB or cache if needed
        # For microservices, you can attach only user_id to request
        user = type('UserObj', (object,), {'id': user_id, 'email': email})

        return (user, None)

