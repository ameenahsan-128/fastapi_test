"""
🟡 LEVEL 2: FastAPI with Async & Dependencies (20 minutes)

CHALLENGE: Create an async FastAPI app with dependency injection

REQUIREMENTS:
1. Create a Product API with async endpoints
2. Implement a simple authentication dependency
3. Product model: id, name, price, in_stock
4. Endpoints:
   - GET /products - Get all products (public)
   - GET /products/{id} - Get product (public)
   - POST /products - Create product (requires auth)
   - PUT /products/{id} - Update product (requires auth)
   - DELETE /products/{id} - Delete product (requires auth)

5. Auth: Check for "X-API-Key" header = "secret123"
6. Use async/await for all endpoints

HINTS:
- Use Depends() for dependency injection
- Create a verify_api_key dependency function
- Use async def for all endpoints
- Raise HTTPException(401) for unauthorized

⏱️ START YOUR TIMER NOW!
"""

from fastapi import FastAPI, HTTPException, Depends, Header
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI()


# Pydantic Models
class ProductBase(BaseModel):
    """Base product model"""
    pass  # TODO: Define fields


class ProductCreate(ProductBase):
    pass


class Product(ProductBase):
    id: int


# In-memory storage
products: List[Product] = []
next_id = 1


# Dependency for API key verification
async def verify_api_key(x_api_key: str = Header(...)):
    """Verify API key from header"""
    pass  # TODO: Implement this


@app.get("/products", response_model=List[Product])
async def get_products():
    """Get all products (public)"""
    pass  # TODO: Implement this


@app.get("/products/{product_id}", response_model=Product)
async def get_product(product_id: int):
    """Get a specific product (public)"""
    pass  # TODO: Implement this


@app.post("/products", response_model=Product, status_code=201)
async def create_product(
    product: ProductCreate,
    api_key: str = Depends(verify_api_key)
):
    """Create a product (requires auth)"""
    pass  # TODO: Implement this


@app.put("/products/{product_id}", response_model=Product)
async def update_product(
    product_id: int,
    product: ProductCreate,
    api_key: str = Depends(verify_api_key)
):
    """Update a product (requires auth)"""
    pass  # TODO: Implement this


@app.delete("/products/{product_id}")
async def delete_product(
    product_id: int,
    api_key: str = Depends(verify_api_key)
):
    """Delete a product (requires auth)"""
    pass  # TODO: Implement this


# TESTING COMMANDS:
"""
# Get products (no auth needed)
curl http://localhost:8000/products

# Create product (with auth)
curl -X POST http://localhost:8000/products -H "Content-Type: application/json" -H "X-API-Key: secret123" -d '{"name": "Laptop", "price": 999.99, "in_stock": true}'

# Create product (without auth - should fail)
curl -X POST http://localhost:8000/products -H "Content-Type: application/json" -d '{"name": "Laptop", "price": 999.99, "in_stock": true}'

# Update product (with auth)
curl -X PUT http://localhost:8000/products/1 -H "Content-Type: application/json" -H "X-API-Key: secret123" -d '{"name": "Gaming Laptop", "price": 1299.99, "in_stock": true}'

# Delete product (with auth)
curl -X DELETE http://localhost:8000/products/1 -H "X-API-Key: secret123"
"""
