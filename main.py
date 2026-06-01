from fastapi import FastAPI, Request
from mockData import products
from dtos import ProductDTO

app = FastAPI()  # FastAPI is the class, we are creating an object of it storing it in the variable app

@app.get("/")
def home():
    return "Welcome to FastAPI series"

@app.get("/contact")
def contact():
    return "Contact us at anytime"

@app.get("/products")
def get_products():
    return products

# Path parameter 
@app.get("/product/{product_id}")
def get_product(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product
    return {"message": "Product not found"}

# Query parameter
@app.get("/greet")
def greet_user(name: str, age: int):
    return {"message": f"Hello {name}, you are {age} years old!"}

# how to handle if there are n number of query parameters 
@app.get("/greeting")
def greeting_user(request: Request):
    query_params = request.query_params
    name = query_params.get("name")
    age = query_params.get("age")
    return {"message": f"Hello {name}, you are {age} years old!"}


#different http methods
@app.post("/create_product")
def create_product(product_data: ProductDTO):
    product_data_dict = product_data.model_dump()  # Convert the Pydantic model to a dictionary
    products.append(product_data_dict)  # Add the new product to the products list
    
    return {"status": "Product created successfully", "product": product_data_dict}

@app.put("/update_product/{product_id}")
def update_product(product_id: int, updated_data: ProductDTO):
    for index, product in enumerate(products):
        if product["id"] == product_id:
            updated_product = updated_data.model_dump()
            products[index] = updated_product  # Update the product with the new data
            return {"status": "Product updated successfully", "product": updated_product}
    return {"message": "Product not found"}


@app.delete("/delete_product/{product_id}")
def delete_product(product_id: int):
    for index, product in enumerate(products):
        if product["id"] == product_id:
            deleted_product = products.pop(index)  # Remove the product from the list
            return {"status": "Product deleted successfully", "product": deleted_product}