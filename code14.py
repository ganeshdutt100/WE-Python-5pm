# main function 
menu ={
    "Burger":100,
    "Pizza":150,
    "Fries":120,
    "Coke":150,
    "Coffee":120
}

cart = []

def add_to_cart(item):
   if item in menu:
      cart.append(item)
      print(item , "added to your cart ")
   else:
      print("Sorry , we don`t have : ",item)

def apply_discount(total_amount):
   if total_amount >= 300:
      discount =  total_amount * 0.10
      print("10% Discount applied : ",discount , " Rupees" )
      return total_amount  - discount
   return total_amount

def delivery_boy(status):
   print( "Delivery Boy says : ", status)

   

def smart_cafe(fun):
    print("Welcome to smart cafe")
    print("Today`s Menu " , menu )

    while True:
        order = input("What would you like  ,  (Type - done , to finish )")
        if order == "done":
         break
        add_to_cart(order)

    print(" \n Generating Bill")   

    total_bill  = 0 

    for item in cart:
       total_bill = total_bill + menu[item]
      

    print("your bill :" , total_bill ,"Rupees")


    final_bill =  apply_discount(total_bill)

    print( "Please Pay : "  ,final_bill , "Rupees.  Thank You")
    

    fun("Food  is on the way")



smart_cafe(delivery_boy)

