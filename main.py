from fastapi import FastAPI,HTTPException
import mysql.connector
from database.products import create_product,read_products,update_product,delete_products 
from schemas.product import ProductUpdate,ProductCreate

app = FastAPI()

@app.post("/products")
def add_product(product:ProductCreate):
    try:
        new_id = create_product(product.name,product.description,product.price,product.quantity,product.category)
        return {"massage":"product added successfully","product_id":new_id}
    except mysql.connector.Error as e:
        raise HTTPException(status_code=500,detail=str(e))
    
@app.get("/products")
def get_all_products():
    try:
        return read_products()
    except mysql.connector.Error as e:
        raise HTTPException(status_code=500,detail=str(e))

@app.get("/products/{product_id}")
def get_product(product_id:int):
    try:
        product = read_products(product_id)
    except mysql.connector.Error as e:
        raise HTTPException(status_code=500,detail=str(e))
    if product is None:
        raise HTTPException(status_code=404,detail="product not found")
    return product

@app.patch("/products/{product_id}") 
def edit_product(product_id:int,product_data:ProductUpdate):
    fields = product_data.model_dump(exclude_unset=True)
    if not fields:
        raise HTTPException(status_code=400,detail="no fields to update!")
    if any(field is None for field in fields.values()):
        raise HTTPException(status_code=422,detail="cannot enter a field with null")
    try:
        existing_product = read_products(product_id)
        if existing_product is None:
            raise HTTPException(status_code=404,detail="product not found")
        update_product(product_id,fields)
        return read_products(product_id)
    except mysql.connector.Error as e:
        raise HTTPException(status_code=500,detail=str(e))

@app.delete("/products/{product_id}")
def remove_product(product_id:int):
    try:
        deleted_rows = delete_products(product_id)
    except mysql.connector.Error as e:
        raise HTTPException(status_code=500,detail=str(e))
    if deleted_rows == 0:
        raise HTTPException(status_code=404,detail="product not found")
    return {"message":f"product {product_id} deleted successfully"}