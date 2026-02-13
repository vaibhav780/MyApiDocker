# Ecommerce API (FastAPI)

This project is a simple ecommerce backend API built with FastAPI. It supports:
- User profile management (create, update, delete)
- Product management (create, update, delete)
- Order management (create, update, delete) with Bearer token authorization

## Features
- RESTful endpoints for users, products, and orders
- JWT Bearer token authentication for order operations
- Dockerized for easy deployment

## Quick Start

1. **Build Docker image:**
   ```sh
   docker build -t ecommerce-api .
   ```
2. **Run the container:**
   ```sh
   docker run -d -p 8000:8000 ecommerce-api
   ```
3. **API Docs:**
   Visit [http://localhost:8000/docs](http://localhost:8000/docs)

---

Replace this README with more details as you customize the project.
