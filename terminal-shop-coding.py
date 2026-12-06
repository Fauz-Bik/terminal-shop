item_tracking = []
money = 10
running_total = 0
while True:
      found = False
      is_price = False
      price = None

      items_names_with_price = {
        "APPLE":9.50,
        "BANANA":6.20,
        "MILK": 4.21

    }
      
      asking_user = input("What do you want to do?").upper()
      
      for item_name in items_names_with_price:
        if item_name == asking_user:
            price = items_names_with_price.get(asking_user)
            is_price = True
            found = True
            print(f"This is the price £{price}")
            if money >= price:
                item_tracking.append(asking_user)
                running_total+=price
            else:
                break
        
        
      if found == False and is_price == False and asking_user != "EXIT" and asking_user!= "VIEW":
        print("Sorry I did not understand you")

      elif asking_user.upper() == "EXIT":
         print("Thanks for shopping bro")
         break
      
      elif asking_user.upper() == "VIEW":
            print("This is your basket" , item_tracking)
            if type(money)== float and money == round(money,1):
               print(f"You have £{money} left in your bank account")
            elif type(money) == float and money == round(money,2):
               print(f"You have £{money} left in your bank account")
            elif type(money) == int:
                print(f"You have £{money} left in your bank account")
            else:
               print(f"You have £{round(money,2)} left in your bank account")
        
      elif money >= price and is_price == True:
         money-=price
      elif is_price == False:
        break
     
      elif money == 0:
        print("You have run out of money")
        break
           
      elif money < price:
        print("Not enough money to purchase.")
        break
        
          
     
        

      
      
      
               
        
         

if type(money)== float and money == round(money,1):
    print(f"You have £{money} left in your bank account")

elif type(money) == float and money == round(money,2):
    print(f"You have £{money} left in your bank account")

else:
    print(f"You have £{round(money,2)} left in your bank account")

print(f"You used £{running_total} money")
print("This is your basket" ,item_tracking)
