# Django From Scratch - Complete Beginner Tutorial

**Goal**: Understand how Django works by building a simple blog from scratch

**Time**: 60-90 minutes

---

## 📚 What You'll Learn

1. How to create a Django project
2. How apps work in Django
3. Models, Views, URLs, Templates
4. Django ORM basics
5. Admin interface
6. How everything connects

---

## 🚀 Step-by-Step Tutorial

### Step 1: Install Django (2 min)

```bash
# Create a practice directory
mkdir django_from_scratch
cd django_from_scratch

# Install Django
pip install django

# Verify installation
python -m django --version
```

---

### Step 2: Create a Django Project (3 min)

```bash
# Create project named 'myblog'
django-admin startproject myblog

# Navigate into project
cd myblog

# See what was created
ls -la
```

**What got created:**
```
myblog/
├── manage.py          # Command-line utility
└── myblog/            # Project package
    ├── __init__.py
    ├── settings.py    # Project settings
    ├── urls.py        # URL routing
    ├── asgi.py        # ASGI config
    └── wsgi.py        # WSGI config
```

**Test it:**
```bash
python manage.py runserver
# Visit: http://localhost:8000
# You should see Django welcome page!
```

---

### Step 3: Create Your First App (5 min)

```bash
# Create an app called 'posts'
python manage.py startapp posts
```

**What got created:**
```
posts/
├── __init__.py
├── admin.py          # Admin interface config
├── apps.py           # App configuration
├── models.py         # Database models
├── tests.py          # Tests
├── views.py          # View functions
└── migrations/       # Database migrations
```

**Register the app** in `myblog/settings.py`:
```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'posts',  # Add this line
]
```

---

### Step 4: Create Your First Model (10 min)

**Edit `posts/models.py`:**
```python
from django.db import models

class Post(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    author = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    published = models.BooleanField(default=False)
    
    def __str__(self):
        return self.title
    
    class Meta:
        ordering = ['-created_at']  # Newest first
```

**Create and run migrations:**
```bash
# Create migration files
python manage.py makemigrations

# Apply migrations to database
python manage.py migrate
```

**What happened:**
- Django created a SQLite database (`db.sqlite3`)
- Created a table for your Post model
- Table name: `posts_post`

---

### Step 5: Use Django Admin (10 min)

**Create superuser:**
```bash
python manage.py createsuperuser
# Username: admin
# Email: admin@example.com
# Password: admin123
```

**Register model in `posts/admin.py`:**
```python
from django.contrib import admin
from .models import Post

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'published', 'created_at']
    list_filter = ['published', 'created_at']
    search_fields = ['title', 'content']
```

**Test it:**
```bash
python manage.py runserver
# Visit: http://localhost:8000/admin
# Login with your superuser credentials
# Add some posts!
```

---

### Step 6: Create Your First View (10 min)

**Edit `posts/views.py`:**
```python
from django.http import JsonResponse
from .models import Post

def post_list(request):
    """Get all posts"""
    posts = Post.objects.all()
    data = [{
        'id': post.id,
        'title': post.title,
        'content': post.content,
        'author': post.author,
        'created_at': post.created_at.isoformat(),
        'published': post.published
    } for post in posts]
    
    return JsonResponse(data, safe=False)


def post_detail(request, post_id):
    """Get a specific post"""
    try:
        post = Post.objects.get(id=post_id)
        data = {
            'id': post.id,
            'title': post.title,
            'content': post.content,
            'author': post.author,
            'created_at': post.created_at.isoformat(),
            'published': post.published
        }
        return JsonResponse(data)
    except Post.DoesNotExist:
        return JsonResponse({'error': 'Post not found'}, status=404)
```

---

### Step 7: Configure URLs (10 min)

**Create `posts/urls.py`:**
```python
from django.urls import path
from . import views

urlpatterns = [
    path('', views.post_list, name='post_list'),
    path('<int:post_id>/', views.post_detail, name='post_detail'),
]
```

**Update `myblog/urls.py`:**
```python
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('posts/', include('posts.urls')),  # Add this line
]
```

**Test it:**
```bash
# Visit: http://localhost:8000/posts/
# Visit: http://localhost:8000/posts/1/
```

---

### Step 8: Add More Views (15 min)

**Add create, update, delete views in `posts/views.py`:**
```python
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
import json

@csrf_exempt
@require_http_methods(["POST"])
def post_create(request):
    """Create a new post"""
    try:
        data = json.loads(request.body)
        
        post = Post.objects.create(
            title=data['title'],
            content=data['content'],
            author=data['author'],
            published=data.get('published', False)
        )
        
        return JsonResponse({
            'id': post.id,
            'title': post.title,
            'content': post.content,
            'author': post.author,
            'created_at': post.created_at.isoformat(),
            'published': post.published
        }, status=201)
    
    except (KeyError, json.JSONDecodeError) as e:
        return JsonResponse({'error': str(e)}, status=400)


@csrf_exempt
@require_http_methods(["PUT"])
def post_update(request, post_id):
    """Update a post"""
    try:
        post = Post.objects.get(id=post_id)
        data = json.loads(request.body)
        
        post.title = data.get('title', post.title)
        post.content = data.get('content', post.content)
        post.author = data.get('author', post.author)
        post.published = data.get('published', post.published)
        post.save()
        
        return JsonResponse({
            'id': post.id,
            'title': post.title,
            'content': post.content,
            'author': post.author,
            'created_at': post.created_at.isoformat(),
            'published': post.published
        })
    
    except Post.DoesNotExist:
        return JsonResponse({'error': 'Post not found'}, status=404)
    except json.JSONDecodeError:
        return JsonResponse({'error': 'Invalid JSON'}, status=400)


@csrf_exempt
@require_http_methods(["DELETE"])
def post_delete(request, post_id):
    """Delete a post"""
    try:
        post = Post.objects.get(id=post_id)
        post.delete()
        return JsonResponse({'message': 'Post deleted successfully'})
    except Post.DoesNotExist:
        return JsonResponse({'error': 'Post not found'}, status=404)
```

**Update `posts/urls.py`:**
```python
from django.urls import path
from . import views

urlpatterns = [
    path('', views.post_list, name='post_list'),
    path('create/', views.post_create, name='post_create'),
    path('<int:post_id>/', views.post_detail, name='post_detail'),
    path('<int:post_id>/update/', views.post_update, name='post_update'),
    path('<int:post_id>/delete/', views.post_delete, name='post_delete'),
]
```

---

### Step 9: Test Your API (10 min)

```bash
# Create a post
curl -X POST http://localhost:8000/posts/create/ \
  -H "Content-Type: application/json" \
  -d '{"title": "My First Post", "content": "Hello Django!", "author": "John", "published": true}'

# Get all posts
curl http://localhost:8000/posts/

# Get specific post
curl http://localhost:8000/posts/1/

# Update post
curl -X PUT http://localhost:8000/posts/1/update/ \
  -H "Content-Type: application/json" \
  -d '{"title": "Updated Title", "content": "Updated content", "author": "John", "published": true}'

# Delete post
curl -X DELETE http://localhost:8000/posts/1/delete/
```

---

## 🎓 Key Concepts Explained

### 1. **Project vs App**
- **Project**: The entire Django application (myblog)
- **App**: A module within the project (posts)
- One project can have multiple apps

### 2. **Models**
- Python classes that represent database tables
- Each attribute = database column
- Django ORM handles SQL for you

### 3. **Views**
- Functions that handle HTTP requests
- Return HTTP responses (JSON, HTML, etc.)
- Business logic goes here

### 4. **URLs**
- Map URLs to views
- `posts/urls.py` = app-level URLs
- `myblog/urls.py` = project-level URLs

### 5. **Migrations**
- Track changes to models
- `makemigrations` = Create migration files
- `migrate` = Apply changes to database

### 6. **ORM Queries**
```python
# Get all
Post.objects.all()

# Get one
Post.objects.get(id=1)

# Filter
Post.objects.filter(published=True)

# Create
Post.objects.create(title="...", content="...")

# Update
post.title = "New Title"
post.save()

# Delete
post.delete()
```

---

## 📁 Final Project Structure

```
django_from_scratch/
└── myblog/
    ├── db.sqlite3              # Database
    ├── manage.py               # CLI utility
    ├── myblog/                 # Project config
    │   ├── settings.py
    │   ├── urls.py
    │   └── ...
    └── posts/                  # Your app
        ├── models.py           # Post model
        ├── views.py            # CRUD views
        ├── urls.py             # URL routing
        ├── admin.py            # Admin config
        └── migrations/         # DB migrations
```

---

## 🔄 How It All Connects

```
1. User visits: http://localhost:8000/posts/

2. Django checks: myblog/urls.py
   → Finds: path('posts/', include('posts.urls'))

3. Django checks: posts/urls.py
   → Finds: path('', views.post_list)

4. Django calls: posts/views.py → post_list()

5. View queries: Post.objects.all()

6. ORM queries: Database (db.sqlite3)

7. View returns: JsonResponse with data

8. User receives: JSON response
```

---

## 🚀 Next Steps

### Add More Features:
1. **Comments**: Create a Comment model with ForeignKey to Post
2. **Categories**: Add categories to posts
3. **Search**: Add search functionality
4. **Pagination**: Limit posts per page
5. **Authentication**: Add user login

### Learn Django REST Framework:
- After understanding basic Django
- DRF makes API development easier
- See: `django/challenges/02_level2_drf.py`

---

## 💡 Common Mistakes to Avoid

1. **Forgetting migrations**: Always run `makemigrations` and `migrate`
2. **Not registering app**: Add app to `INSTALLED_APPS`
3. **Wrong URL patterns**: Check `urls.py` carefully
4. **Forgetting `@csrf_exempt`**: Needed for API endpoints
5. **Not handling exceptions**: Always catch `DoesNotExist`

---

## 📚 Resources

- **Official Tutorial**: https://docs.djangoproject.com/en/stable/intro/tutorial01/
- **Django Girls Tutorial**: https://tutorial.djangogirls.org/
- **Django for APIs**: https://djangoforapis.com/

---

## ✅ Practice Exercise

**Build a TODO API from scratch:**
1. Create new Django project
2. Create `todos` app
3. Create `Todo` model (title, completed, created_at)
4. Create CRUD views
5. Configure URLs
6. Test with curl

**Time yourself**: Can you do it in 30 minutes?

---

## 🎯 When to Use This Tutorial

- **Before Week 3**: Do this tutorial before starting Django challenges
- **When Stuck**: Reference this when Django concepts are unclear
- **For Practice**: Rebuild this project from memory

**This tutorial prepares you for**: `django/challenges/01_level1_models_views.py`
