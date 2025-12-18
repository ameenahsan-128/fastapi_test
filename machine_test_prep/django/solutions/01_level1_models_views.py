"""
SOLUTIONS: Django Models & Views
"""

# ============= models.py =============
from django.db import models

class Article(models.Model):
    """Article model"""
    title = models.CharField(max_length=200)
    content = models.TextField()
    author = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    published = models.BooleanField(default=False)
    
    def __str__(self):
        return self.title
    
    class Meta:
        ordering = ['-created_at']


# ============= views.py =============
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt
from .models import Article
import json


@require_http_methods(["GET"])
def article_list(request):
    """Get all articles"""
    articles = Article.objects.all()
    data = [{
        'id': article.id,
        'title': article.title,
        'content': article.content,
        'author': article.author,
        'created_at': article.created_at.isoformat(),
        'published': article.published
    } for article in articles]
    
    return JsonResponse(data, safe=False)


@require_http_methods(["GET"])
def article_detail(request, article_id):
    """Get a specific article"""
    try:
        article = Article.objects.get(id=article_id)
        data = {
            'id': article.id,
            'title': article.title,
            'content': article.content,
            'author': article.author,
            'created_at': article.created_at.isoformat(),
            'published': article.published
        }
        return JsonResponse(data)
    except Article.DoesNotExist:
        return JsonResponse({'error': 'Article not found'}, status=404)


@csrf_exempt
@require_http_methods(["POST"])
def article_create(request):
    """Create a new article"""
    try:
        data = json.loads(request.body)
        
        # Validate required fields
        if not data.get('title') or not data.get('content') or not data.get('author'):
            return JsonResponse({'error': 'Title, content, and author are required'}, status=400)
        
        # Create article
        article = Article.objects.create(
            title=data['title'],
            content=data['content'],
            author=data['author'],
            published=data.get('published', False)
        )
        
        return JsonResponse({
            'id': article.id,
            'title': article.title,
            'content': article.content,
            'author': article.author,
            'created_at': article.created_at.isoformat(),
            'published': article.published
        }, status=201)
    
    except json.JSONDecodeError:
        return JsonResponse({'error': 'Invalid JSON'}, status=400)


@csrf_exempt
@require_http_methods(["PUT"])
def article_update(request, article_id):
    """Update an article"""
    try:
        article = Article.objects.get(id=article_id)
        data = json.loads(request.body)
        
        # Update fields
        article.title = data.get('title', article.title)
        article.content = data.get('content', article.content)
        article.author = data.get('author', article.author)
        article.published = data.get('published', article.published)
        article.save()
        
        return JsonResponse({
            'id': article.id,
            'title': article.title,
            'content': article.content,
            'author': article.author,
            'created_at': article.created_at.isoformat(),
            'published': article.published
        })
    
    except Article.DoesNotExist:
        return JsonResponse({'error': 'Article not found'}, status=404)
    except json.JSONDecodeError:
        return JsonResponse({'error': 'Invalid JSON'}, status=400)


@csrf_exempt
@require_http_methods(["DELETE"])
def article_delete(request, article_id):
    """Delete an article"""
    try:
        article = Article.objects.get(id=article_id)
        article.delete()
        return JsonResponse({'message': 'Article deleted successfully'})
    except Article.DoesNotExist:
        return JsonResponse({'error': 'Article not found'}, status=404)


# KEY LEARNING POINTS:
# 1. Django ORM: models.Model base class
# 2. Field types: CharField, TextField, DateTimeField, BooleanField
# 3. auto_now_add=True for automatic timestamp
# 4. Meta class for model configuration
# 5. __str__ method for string representation
# 6. QuerySet methods: all(), get(), create(), save(), delete()
# 7. JsonResponse for JSON responses
# 8. @require_http_methods for HTTP method restriction
# 9. @csrf_exempt to disable CSRF (only for API, not for web forms!)
# 10. DoesNotExist exception handling
# 11. json.loads(request.body) to parse JSON
# 12. .isoformat() for datetime serialization

# DJANGO ORM PATTERNS:
# 1. Model.objects.all() - Get all records
# 2. Model.objects.get(id=x) - Get single record (raises DoesNotExist)
# 3. Model.objects.filter(field=value) - Get filtered records
# 4. Model.objects.create(**data) - Create and save
# 5. instance.save() - Save changes
# 6. instance.delete() - Delete record

# COMMON MISTAKES:
# 1. Forgetting migrations (makemigrations, migrate)
# 2. Not handling DoesNotExist
# 3. Using get() when filter() is safer
# 4. Forgetting @csrf_exempt for API endpoints
# 5. Not validating input data
# 6. Returning Python objects instead of JSON
# 7. Not setting safe=False for list responses
# 8. Forgetting to call .save() after modifying instance
