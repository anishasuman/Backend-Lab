from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

#doing middleware configuration
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_methods=["GET", "POST", "DELETE"],
    allow_headers=["*"]
)

cart = []
@app.get("/cart")
def show_cart():
    return{"cart":cart} #json response created

#basemodel code
class Product(BaseModel):
    product_name : str
    product_price: float

#backend me request bhejte hain
@app.post("/cart")
def add_product(product: Product):
    cart.append({
        "product_name":product.product_name,
        "product_price":product.product_price
    })
    return{
            "message": "added successfully",
            "cart":cart
    }

@app.delete("/cart/{product_name}")
def product_name(product_name: str):
    for product in cart:
        if product["product_name"] == product_name:
            cart.remove(product)
            return{
                "message": "removed successfully",
                "cart":cart
            }
        
    raise HTTPException(
        status_code=404, 
        detail="Product not Available"
    )






# # product = input("Enter the product Name: ")
# # cart.append(product)
# # print("Selected item is " + str(cart))
# while True:
#     #add product
#     product = input("Enter Product Name : ")
#     if(product == "exit"):
#         break
#     cart.append(product)
#     print("Product added to Cart")

# print("Final Product added to the cart : ", ", ".join(cart))

#     #   remv item 
# product = input("Product remove  : ")
# if product in cart:
#     cart.remove(product)
#     print("Item Removed")
# else:
#     print("Not Found!")

# #final output 
# print("Updated cart Items = ",", ".join(cart))

        
        


    







