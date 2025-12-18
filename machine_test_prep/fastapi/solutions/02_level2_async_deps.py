"""
SOLUTIONS: FastAPI with Async & Dependencies
"""

from fastapi import FastAPI, HTTPException, Depends, Header
from pydantic import BaseModel
from typing import List

app = FastAPI()


# Pydantic Models
class ProductBase(BaseModel):
    """Base product model"""
    name: str
    price: float
    in_stock: bool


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
    if x_api_key != "secret123":
        raise HTTPException(
            status_code=401,
            detail="Invalid API key",
            headers={"WWW-Authenticate": "ApiKey"}
        )
    return x_api_key


@app.get("/products", response_model=List[Product])
async def get_products():
    """Get all products (public)"""
    return products


@app.get("/products/{product_id}", response_model=Product)
async def get_product(product_id: int):
    """Get a specific product (public)"""
    product = next((p for p in products if p.id == product_id), None)
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


@app.post("/products", response_model=Product, status_code=201)
async def create_product(
    product: ProductCreate,
    api_key: str = Depends(verify_api_key)
):
    """Create a product (requires auth)"""
    global next_id
    
    new_product = Product(
        id=next_id,
        name=product.name,
        price=product.price,
        in_stock=product.in_stock
    )
    products.append(new_product)
    next_id += 1
    
    return new_product


@app.put("/products/{product_id}", response_model=Product)
async def update_product(
    product_id: int,
    product_update: ProductCreate,
    api_key: str = Depends(verify_api_key)
):
    """Update a product (requires auth)"""
    product = next((p for p in products if p.id == product_id), None)
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    
    product.name = product_update.name
    product.price = product_update.price
    product.in_stock = product_update.in_stock
    
    return product


@app.delete("/products/{product_id}")
async def delete_product(
    product_id: int,
    api_key: str = Depends(verify_api_key)
):
    """Delete a product (requires auth)"""
    global products
    product = next((p for p in products if p.id == product_id), None)
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    
    products = [p for p in products if p.id != product_id]
    return {"message": "Product deleted successfully"}


# KEY LEARNING POINTS:
# 1. async/await for asynchronous operations
# 2. Depends() for dependency injection
# 3. Header(...) to extract headers (... means required)
# 4. Dependencies run before endpoint logic
# 5. Dependencies can raise HTTPException
# 6. Reusable dependencies (DRY principle)
# 7. 401 status for unauthorized
# 8. WWW-Authenticate header for auth challenges
# 9. Dependencies can return values
# 10. Type hints in dependency parameters

# DEPENDENCY INJECTION BENEFITS:
# 1. Code reuse (don't repeat auth logic)
# 2. Testability (can mock dependencies)
# 3. Separation of concerns
# 4. Automatic documentation
# 5. Type safety

# ASYNC vs SYNC:
# 1. Use async for I/O operations (database, API calls)
# 2. Use sync for CPU-bound operations
# 3. async doesn't make code faster automatically
# 4. async allows handling more concurrent requests
# 5. In this example, async is overkill (no I/O), but good practice

# COMMON MISTAKES:
# 1. Forgetting async keyword
# 2. Not using Depends() wrapper
# 3. Wrong header name (x_api_key vs X-API-Key)
# 4. Returning None instead of raising HTTPException
# 5. Not understanding when to use async
