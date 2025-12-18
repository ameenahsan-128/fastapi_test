"""
🟢 LEVEL 1: Django Models & Views (25 minutes)

CHALLENGE: Create a simple Django app for managing Articles

SETUP:
1. This assumes you have a Django project created
2. Create an 'articles' app
3. Define Article model
4. Create views for CRUD operations

REQUIREMENTS:
1. Article model: title, content, author, created_at, published
2. Views (function-based):
   - article_list - List all articles
   - article_detail - Show single article
   - article_create - Create new article
   - article_update - Update article
   - article_delete - Delete article

3. Use Django ORM for database operations
4. Return JSON responses

HINTS:
- Use JsonResponse for responses
- Use @require_http_methods decorator
- Handle DoesNotExist exception
- Use model.objects.all(), get(), create(), etc.

⏱️ START YOUR TIMER NOW!

NOTE: This is models.py and views.py combined for practice
"""

# ============= models.py =============
from django.db import models

class Article(models.Model):
    """Article model"""
    pass  # TODO: Define fields
    
    def __str__(self):
        pass  # TODO: Implement this
    
    class Meta:
        ordering = ['-created_at']


# ============= views.py =============
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt
import json

@require_http_methods(["GET"])
def article_list(request):
    """Get all articles"""
    pass  # TODO: Implement this


@require_http_methods(["GET"])
def article_detail(request, article_id):
    """Get a specific article"""
    pass  # TODO: Implement this


@csrf_exempt
@require_http_methods(["POST"])
def article_create(request):
    """Create a new article"""
    pass  # TODO: Implement this


@csrf_exempt
@require_http_methods(["PUT"])
def article_update(request, article_id):
    """Update an article"""
    pass  # TODO: Implement this


@csrf_exempt
@require_http_methods(["DELETE"])
def article_delete(request, article_id):
    """Delete an article"""
    pass  # TODO: Implement this


# ============= urls.py =============
# from django.urls import path
# from . import views
#
# urlpatterns = [
#     path('articles/', views.article_list, name='article_list'),
#     path('articles/<int:article_id>/', views.article_detail, name='article_detail'),
#     path('articles/create/', views.article_create, name='article_create'),
#     path('articles/<int:article_id>/update/', views.article_update, name='article_update'),
#     path('articles/<int:article_id>/delete/', views.article_delete, name='article_delete'),
# ]


# TESTING COMMANDS:
"""
# Create article
curl -X POST http://localhost:8000/articles/create/ -H "Content-Type: application/json" -d '{"title": "Django Basics", "content": "Learning Django...", "author": "John", "published": true}'

# Get all articles
curl http://localhost:8000/articles/

# Get specific article
curl http://localhost:8000/articles/1/

# Update article
curl -X PUT http://localhost:8000/articles/1/update/ -H "Content-Type: application/json" -d '{"title": "Django Advanced", "content": "Advanced Django...", "author": "John", "published": true}'

# Delete article
curl -X DELETE http://localhost:8000/articles/1/delete/
"""
