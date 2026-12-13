from database.conection import db_action
ALLOWED_UPDATE_FIELDS = {
    "name",
    "description",
    "category",
    "price",
    "quantity"
}

def create_product(name,description,price,quantity,category):
    query = """
INSERT INTO products (name,description,price,quantity,category)
VALUES (%s,%s,%s,%s,%s)"""
    return db_action(query,(name,description,price,quantity,category),fetch="lastrowid")

def read_products(product_id = None):
    if product_id is None:
        return db_action("SELECT * FROM products ORDER BY id",fetch="all")
    return db_action("SELECT * FROM products WHERE id = %s",(product_id,),fetch="one")

def update_product(product_id,fields:dict):
    if not fields:
        raise ValueError("no fields provided to update")
    invalid_fields = set(fields) - ALLOWED_UPDATE_FIELDS
    if invalid_fields:
        raise ValueError (f"Fields cannot be updated: {sorted(invalid_fields)}")
    set_clause = ",".join(f"{column} = %s" for column in fields)
    values = tuple(fields.values()) + (product_id,)
    query = f"UPDATE products SET {set_clause} WHERE id = %s"
    return db_action(query,values)

def delete_products(product_id):
    return db_action("DELETE FROM products WHERE id = %s",(product_id,))

