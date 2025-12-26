from uuid import UUID

from fastapi import FastAPI, HTTPException

from model import Product

app = FastAPI()

products = []

@app.get("/")
def read_all():
    return products

@app.post("/products")
def create_product(product: Product):
    products.append(product)
    return "Product created"

@app.put("/products/{id}")
@app.put("/products/{id}")
def update_product(id: UUID, product: Product):
    for i, p in enumerate(products):
        if p.id == id:
            # We update the item in the list with the new data
            # We keep the ID from the URL to ensure it stays consistent
            product.id = id
            products[i] = product
            return {"message": "Product updated", "product": product}

    raise HTTPException(status_code=404, detail="Product not found")


@app.delete("/products/{id}")
def delete_product(id: UUID):
    for i, p in enumerate(products):
        if p.id == id:
            products.remove(p)
            return "Product deleted"

    raise HTTPException(status_code=404, detail="Product not found")





