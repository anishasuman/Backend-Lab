cart = []
# product = input("Enter the product Name: ")
# cart.append(product)
# print("Selected item is " + str(cart))
while True:
    #add product
    product = input("Enter Product Name : ")
    if(product == "exit"):
        break
    cart.append(product)
    print("Product added to Cart")

print("Final Product added to the cart : ", ", ".join(cart))

    #   remv item 
product = input("Product remove  : ")
if product in cart:
    cart.remove(product)
    print("Item Removed")
else:
    print("Not Found!")

#final output 
print("Updated cart Items = ",", ".join(cart))

        
        


    







