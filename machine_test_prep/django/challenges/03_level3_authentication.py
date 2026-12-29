"""
🔴 LEVEL 3: Django JWT Authentication (30 minutes)

CHALLENGE: Implement complete JWT authentication system

REQUIREMENTS:
1. User registration with password hashing
2. Login with JWT token generation
3. Token refresh mechanism
4. Protected endpoints requiring authentication
5. User profile management

SETUP:
pip install djangorestframework djangorestframework-simplejwt

CONCEPTS:
- JWT (JSON Web Tokens)
- Token-based authentication
- Password hashing with Django
- Protected views
- Token refresh
"""

# ============= models.py =============
from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """Custom user model"""
    bio = models.TextField(blank=True)
    avatar = models.URLField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.username


# ============= serializers.py =============
from rest_framework import serializers
from django.contrib.auth.password_validation import validate_password
from .models import User


class UserRegistrationSerializer(serializers.ModelSerializer):
    """Serializer for user registration"""
    password = serializers.CharField(write_only=True, required=True, validators=[validate_password])
    password2 = serializers.CharField(write_only=True, required=True)
    
    class Meta:
        model = User
        fields = ('username', 'email', 'password', 'password2', 'first_name', 'last_name')
    
    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError({"password": "Passwords don't match"})
        return attrs
    
    def create(self, validated_data):
        validated_data.pop('password2')
        user = User.objects.create_user(**validated_data)
        return user


class UserSerializer(serializers.ModelSerializer):
    """Serializer for user profile"""
    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'first_name', 'last_name', 'bio', 'avatar', 'created_at')
        read_only_fields = ('id', 'created_at')


# ============= views.py =============
from rest_framework import status, generics
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate


class RegisterView(generics.CreateAPIView):
    """User registration endpoint"""
    queryset = User.objects.all()
    permission_classes = (AllowAny,)
    serializer_class = UserRegistrationSerializer


@api_view(['POST'])
@permission_classes([AllowAny])
def login_view(request):
    """Login endpoint - returns JWT tokens"""
    username = request.data.get('username')
    password = request.data.get('password')
    
    if not username or not password:
        return Response(
            {'error': 'Username and password required'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    user = authenticate(username=username, password=password)
    
    if user is None:
        return Response(
            {'error': 'Invalid credentials'},
            status=status.HTTP_401_UNAUTHORIZED
        )
    
    # Generate tokens
    refresh = RefreshToken.for_user(user)
    
    return Response({
        'refresh': str(refresh),
        'access': str(refresh.access_token),
        'user': UserSerializer(user).data
    })


@api_view(['GET', 'PUT'])
@permission_classes([IsAuthenticated])
def profile_view(request):
    """Get or update user profile"""
    if request.method == 'GET':
        serializer = UserSerializer(request.user)
        return Response(serializer.data)
    
    elif request.method == 'PUT':
        serializer = UserSerializer(request.user, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def protected_view(request):
    """Example protected endpoint"""
    return Response({
        'message': f'Hello {request.user.username}! This is a protected endpoint.',
        'user_id': request.user.id
    })


# ============= urls.py =============
"""
from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from . import views

urlpatterns = [
    path('register/', views.RegisterView.as_view(), name='register'),
    path('login/', views.login_view, name='login'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('profile/', views.profile_view, name='profile'),
    path('protected/', views.protected_view, name='protected'),
]
"""


# ============= settings.py additions =============
"""
INSTALLED_APPS = [
    ...
    'rest_framework',
    'rest_framework_simplejwt',
]

REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': (
        'rest_framework_simplejwt.authentication.JWTAuthentication',
    ),
}

from datetime import timedelta

SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(minutes=60),
    'REFRESH_TOKEN_LIFETIME': timedelta(days=1),
    'ROTATE_REFRESH_TOKENS': False,
    'BLACKLIST_AFTER_ROTATION': True,
    'ALGORITHM': 'HS256',
    'SIGNING_KEY': SECRET_KEY,
    'AUTH_HEADER_TYPES': ('Bearer',),
}

AUTH_USER_MODEL = 'your_app.User'
"""


# ============= TESTING COMMANDS =============
"""
# Register user
curl -X POST http://localhost:8000/api/register/ \\
  -H "Content-Type: application/json" \\
  -d '{
    "username": "john",
    "email": "john@example.com",
    "password": "SecurePass123!",
    "password2": "SecurePass123!",
    "first_name": "John",
    "last_name": "Doe"
  }'

# Login
curl -X POST http://localhost:8000/api/login/ \\
  -H "Content-Type: application/json" \\
  -d '{
    "username": "john",
    "password": "SecurePass123!"
  }'

# Access protected endpoint
curl http://localhost:8000/api/protected/ \\
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"

# Get profile
curl http://localhost:8000/api/profile/ \\
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"

# Update profile
curl -X PUT http://localhost:8000/api/profile/ \\
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \\
  -H "Content-Type: application/json" \\
  -d '{
    "bio": "Django developer",
    "avatar": "https://example.com/avatar.jpg"
  }'

# Refresh token
curl -X POST http://localhost:8000/api/token/refresh/ \\
  -H "Content-Type: application/json" \\
  -d '{
    "refresh": "YOUR_REFRESH_TOKEN"
  }'
"""


# ============= KEY CONCEPTS =============
"""
1. JWT Authentication:
   - Access token (short-lived, ~1 hour)
   - Refresh token (long-lived, ~1 day)
   - Stateless authentication
   - No server-side session storage

2. Token Structure:
   - Header: Algorithm and token type
   - Payload: User data and claims
   - Signature: Verification

3. Security Best Practices:
   - Hash passwords (Django does this automatically)
   - Validate password strength
   - Use HTTPS in production
   - Set appropriate token lifetimes
   - Implement token refresh
   - Never expose tokens in URLs

4. Django REST Framework:
   - Serializers for validation
   - Generic views for common patterns
   - Permission classes
   - Authentication classes

5. Common Patterns:
   - Registration → Login → Get Token → Use Token
   - Token expires → Refresh → New Access Token
   - Logout → Blacklist Token (optional)
"""


# ============= COMMON MISTAKES =============
"""
1. Not validating password confirmation
2. Storing passwords in plain text
3. Exposing tokens in error messages
4. Not setting token expiration
5. Using access token for everything (should use refresh)
6. Not handling token expiration on frontend
7. Forgetting to add 'Bearer' prefix
8. Not using HTTPS in production
"""
