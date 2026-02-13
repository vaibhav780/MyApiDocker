from fastapi import APIRouter, Depends
from models import Order
from auth import get_current_user
from typing import List

router = APIRouter(prefix="/orders", tags=["orders"])

@router.get("/{order_id}", response_model=Order, summary="Get an order by ID", response_description="The order (requires Bearer token)")
def get_order(order_id: int, user=Depends(get_current_user)):
    """Retrieve an order by ID. Only the authenticated user can access their own order."""
    order = fake_orders_db.get(order_id)
    if order and order.user_id == user["user_id"]:
        return order
    return {"error": "Order not found or not authorized: can only access your own orders"}
fake_orders_db = {}
@router.get("/", response_model=List[Order], summary="Get all orders for user", response_description="List of all orders for the authenticated user (requires Bearer token)")
def get_orders(user=Depends(get_current_user)):
    """Retrieve all orders for the authenticated user."""
    return [order for order in fake_orders_db.values() if order.user_id == user["user_id"]]

@router.post("/", response_model=Order, summary="Create a new order", response_description="The created order (requires Bearer token)")
def create_order(order: Order, user=Depends(get_current_user)):
    """Create a new order. Only the authenticated user can create their own order."""
    order.id = len(fake_orders_db) + 1
    order.user_id = user["user_id"]
    fake_orders_db[order.id] = order
    return order

@router.put("/{order_id}", response_model=Order, summary="Update an order", response_description="The updated order (requires Bearer token)")
def update_order(order_id: int, order: Order, user=Depends(get_current_user)):
    """Update an existing order by ID. Only the authenticated user can update their own order."""
    if order_id not in fake_orders_db:
        return {"error": "Order not found"}
    if fake_orders_db[order_id].user_id != user["user_id"]:
        return {"error": "Not authorized: can only update your own orders"}
    order.id = order_id
    order.user_id = user["user_id"]
    fake_orders_db[order_id] = order
    return order

@router.delete("/{order_id}", summary="Delete an order", response_description="Result of delete operation (requires Bearer token)")
def delete_order(order_id: int, user=Depends(get_current_user)):
    """Delete an order by ID. Only the authenticated user can delete their own order."""
    if order_id in fake_orders_db and fake_orders_db[order_id].user_id == user["user_id"]:
        del fake_orders_db[order_id]
        return {"result": "Order deleted"}
    return {"error": "Order not found or not authorized: can only delete your own orders"}
