"""
SOLUTIONS: Django REST Framework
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
    
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='TODO')
    created_at = models.DateTimeField(auto_now_add=True)
    due_date = models.DateField(null=True, blank=True)
    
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
        model = Task
        fields = ['id', 'title', 'description', 'status', 'created_at', 'due_date']
        read_only_fields = ['id', 'created_at']


# ============= views.py =============
from rest_framework import viewsets, filters, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Task
from .serializers import TaskSerializer

class TaskViewSet(viewsets.ModelViewSet):
    """Task ViewSet with CRUD operations"""
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    filter_backends = [filters.SearchFilter]
    filterset_fields = ['status']
    search_fields = ['title', 'description']
    
    @action(detail=True, methods=['post'])
    def complete(self, request, pk=None):
        """Mark task as complete"""
        task = self.get_object()
        task.status = 'DONE'
        task.save()
        serializer = self.get_serializer(task)
        return Response(serializer.data)


# ============= urls.py =============
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TaskViewSet

router = DefaultRouter()
router.register(r'tasks', TaskViewSet)

urlpatterns = [
    path('', include(router.urls)),
]


# KEY LEARNING POINTS:
# 1. ModelSerializer automatically creates serializer from model
# 2. ViewSet combines list, create, retrieve, update, destroy
# 3. DefaultRouter automatically creates URL patterns
# 4. @action decorator for custom endpoints
# 5. detail=True means action is for single object (/tasks/1/complete/)
# 6. detail=False means action is for collection (/tasks/custom_action/)
# 7. filter_backends for filtering support
# 8. filterset_fields for simple field filtering
# 9. search_fields for search functionality
# 10. read_only_fields in serializer Meta
# 11. choices in model fields
# 12. blank=True allows empty values, null=True allows NULL in DB

# DRF VIEWSET METHODS (auto-generated):
# - list() - GET /tasks/
# - create() - POST /tasks/
# - retrieve() - GET /tasks/1/
# - update() - PUT /tasks/1/
# - partial_update() - PATCH /tasks/1/
# - destroy() - DELETE /tasks/1/

# SERIALIZER PATTERNS:
# 1. fields = '__all__' - Include all fields
# 2. fields = ['field1', 'field2'] - Specific fields
# 3. exclude = ['field1'] - All except specified
# 4. read_only_fields - Cannot be modified
# 5. write_only_fields - Not returned in response

# COMMON MISTAKES:
# 1. Forgetting to register ViewSet with router
# 2. Not including router.urls in urlpatterns
# 3. Wrong detail parameter in @action
# 4. Forgetting to install djangorestframework
# 5. Not adding 'rest_framework' to INSTALLED_APPS
# 6. Not calling save() after modifying object
# 7. Using serializer.data before is_valid()
# 8. Forgetting get_object() in custom actions

# DRF vs PLAIN DJANGO:
# 1. DRF has built-in serialization (vs manual JsonResponse)
# 2. DRF has browsable API (vs no UI)
# 3. DRF has authentication/permissions built-in
# 4. DRF ViewSets reduce code (vs separate views)
# 5. DRF has automatic API documentation
