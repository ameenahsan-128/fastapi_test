"""
🟡 LEVEL 2: Django REST Framework (30 minutes)

CHALLENGE: Create a DRF API for a Task management system

REQUIREMENTS:
1. Task model: title, description, status (choices: TODO, IN_PROGRESS, DONE), created_at, due_date
2. Use Django REST Framework (DRF)
3. Create ModelSerializer
4. Create ViewSet with all CRUD operations
5. Add filtering by status
6. Add custom action to mark task as complete

SETUP:
pip install djangorestframework

HINTS:
- Use ModelSerializer
- Use ModelViewSet
- Use @action decorator for custom actions
- Use filter_backends for filtering

⏱️ START YOUR TIMER NOW!
"""

# ============= models.py =============
from django.db import models

class Task(models.Model):
    """Task model"""
    STATUS_CHOICES = [
        ('TODO', 'To Do'),
        ('IN_PROGRESS', 'In Progress'),
        ('DONE', 'Done'),
    ]
    
    # TODO: Define fields
    pass
    
    def __str__(self):
        return self.title
    
    class Meta:
        ordering = ['-created_at']


# ============= serializers.py =============
from rest_framework import serializers
from .models import Task

class TaskSerializer(serializers.ModelSerializer):
    """Task serializer"""
    class Meta:
        pass  # TODO: Define model and fields


# ============= views.py =============
from rest_framework import viewsets, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Task
from .serializers import TaskSerializer

class TaskViewSet(viewsets.ModelViewSet):
    """Task ViewSet"""
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    # TODO: Add filter_backends
    # TODO: Add filterset_fields
    
    @action(detail=True, methods=['post'])
    def complete(self, request, pk=None):
        """Mark task as complete"""
        pass  # TODO: Implement this


# ============= urls.py =============
# from django.urls import path, include
# from rest_framework.routers import DefaultRouter
# from .views import TaskViewSet
#
# router = DefaultRouter()
# router.register(r'tasks', TaskViewSet)
#
# urlpatterns = [
#     path('', include(router.urls)),
# ]


# TESTING COMMANDS:
"""
# Get all tasks
curl http://localhost:8000/tasks/

# Filter by status
curl http://localhost:8000/tasks/?status=TODO

# Create task
curl -X POST http://localhost:8000/tasks/ -H "Content-Type: application/json" -d '{"title": "Learn DRF", "description": "Study Django REST Framework", "status": "TODO", "due_date": "2024-12-31"}'

# Get specific task
curl http://localhost:8000/tasks/1/

# Update task
curl -X PUT http://localhost:8000/tasks/1/ -H "Content-Type: application/json" -d '{"title": "Learn DRF", "description": "Master Django REST Framework", "status": "IN_PROGRESS", "due_date": "2024-12-31"}'

# Mark as complete (custom action)
curl -X POST http://localhost:8000/tasks/1/complete/

# Delete task
curl -X DELETE http://localhost:8000/tasks/1/

# Browse API in browser
http://localhost:8000/tasks/
"""
