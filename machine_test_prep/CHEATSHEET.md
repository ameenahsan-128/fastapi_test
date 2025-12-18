# Quick Reference Cheat Sheet

## Python Basics

### Lists
```python
# Iteration
for i in range(len(lst)-1, -1, -1):  # Reverse
for i, item in enumerate(lst):        # With index

# Common patterns
result = [x for x in lst if condition]  # Filter
result = [transform(x) for x in lst]    # Map
```

### Dictionaries
```python
# Safe access
value = d.get(key, default)
d.setdefault(key, default)

# Iteration
for key, value in d.items():
for key in d.keys():
for value in d.values():

# Frequency counting
from collections import Counter
freq = Counter(items)
```

### Classes
```python
class MyClass:
    def __init__(self, arg):
        self.arg = arg
    
    def __str__(self):
        return f"MyClass({self.arg})"
```

### Decorators
```python
from functools import wraps

def my_decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        # Before
        result = func(*args, **kwargs)
        # After
        return result
    return wrapper
```

---

## Flask

### Basic Structure
```python
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/path', methods=['GET', 'POST'])
def handler():
    data = request.json
    return jsonify(result), 200

if __name__ == '__main__':
    app.run(debug=True)
```

### Database (SQLite)
```python
import sqlite3

conn = sqlite3.connect('db.db')
conn.row_factory = sqlite3.Row
cursor = conn.execute('SELECT * FROM table WHERE id = ?', (id,))
rows = cursor.fetchall()
conn.commit()
conn.close()
```

### Status Codes
- 200: OK
- 201: Created
- 400: Bad Request
- 404: Not Found
- 500: Server Error

---

## FastAPI

### Basic Structure
```python
from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel

app = FastAPI()

class Item(BaseModel):
    name: str
    price: float

@app.get("/items", response_model=List[Item])
async def get_items():
    return items

@app.post("/items", status_code=201)
async def create_item(item: Item):
    return item
```

### Dependencies
```python
async def verify_token(token: str = Header(...)):
    if token != "valid":
        raise HTTPException(401, "Invalid token")
    return token

@app.get("/protected")
async def protected(token: str = Depends(verify_token)):
    return {"message": "authorized"}
```

---

## Django

### Models
```python
from django.db import models

class MyModel(models.Model):
    name = models.CharField(max_length=100)
    created = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name
    
    class Meta:
        ordering = ['-created']
```

### Views (Function-based)
```python
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods

@require_http_methods(["GET"])
def my_view(request):
    items = MyModel.objects.all()
    data = [{'id': i.id, 'name': i.name} for i in items]
    return JsonResponse(data, safe=False)
```

### ORM Queries
```python
# Get all
MyModel.objects.all()

# Get one (raises DoesNotExist)
MyModel.objects.get(id=1)

# Filter
MyModel.objects.filter(name="test")

# Create
MyModel.objects.create(name="test")

# Update
obj.name = "new"
obj.save()

# Delete
obj.delete()
```

---

## Django REST Framework

### Serializer
```python
from rest_framework import serializers

class MySerializer(serializers.ModelSerializer):
    class Meta:
        model = MyModel
        fields = ['id', 'name', 'created']
        read_only_fields = ['id', 'created']
```

### ViewSet
```python
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

class MyViewSet(viewsets.ModelViewSet):
    queryset = MyModel.objects.all()
    serializer_class = MySerializer
    
    @action(detail=True, methods=['post'])
    def custom_action(self, request, pk=None):
        obj = self.get_object()
        return Response({'status': 'ok'})
```

### URLs
```python
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'items', MyViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
```

---

## Common Patterns to Remember

### Email Validation
```python
import re
pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
is_valid = re.match(pattern, email) is not None
```

### Error Handling
```python
# Flask
return jsonify({"error": "message"}), 404

# FastAPI
raise HTTPException(status_code=404, detail="Not found")

# Django
return JsonResponse({"error": "message"}, status=404)

# Django (ORM)
try:
    obj = Model.objects.get(id=1)
except Model.DoesNotExist:
    return JsonResponse({"error": "Not found"}, status=404)
```

### JSON Parsing
```python
# Flask
data = request.json

# FastAPI
# Automatic with Pydantic models

# Django
import json
data = json.loads(request.body)
```
