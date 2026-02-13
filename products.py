from fastapi import APIRouter
from models import Product
from typing import List

router = APIRouter(prefix="/products", tags=["products"])

fake_products_db = {}

@router.get("/{product_id}", response_model=Product, summary="Get a product by ID", response_description="The product")
def get_product(product_id: int):
    """Retrieve a product by ID."""
    product = fake_products_db.get(product_id)
    if product:
        return product
    return {"error": "Product not found"}

@router.get("/", response_model=List[Product], summary="Get all products", response_description="List of all products")
def get_products():
    """Retrieve all products."""
    return list(fake_products_db.values())

@router.post("/", response_model=Product, summary="Create a new product", response_description="The created product")
def create_product(product: Product):
    """Create a new product."""
    product.id = len(fake_products_db) + 1
    fake_products_db[product.id] = product
    return product

@router.put("/{product_id}", response_model=Product, summary="Update a product", response_description="The updated product")
def update_product(product_id: int, product: Product):
    """Update an existing product by ID."""
    if product_id not in fake_products_db:
        return {"error": "Product not found"}
    product.id = product_id
    fake_products_db[product_id] = product
    return product

@router.delete("/{product_id}", summary="Delete a product", response_description="Result of delete operation")
def delete_product(product_id: int):
    """Delete a product by ID."""
    if product_id in fake_products_db:
        del fake_products_db[product_id]
        return {"result": "Product deleted"}
    return {"error": "Product not found"}
