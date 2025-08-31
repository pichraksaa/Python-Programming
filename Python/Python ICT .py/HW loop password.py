RED = "\033[0;31m"
GREEN = "\033[0;32m"        #ANSI Color
BLUE = "\033[0;34m"
END = "\033[0m"
import time
countinput = 0
while countinput < 3:
      password = input("Enter Password : ")
      if(password == "ICT@123"):
           print(f"{GREEN} PassWord is Correct {END}")
           break  
      else :
          print(f"{RED} Password Is incorrect Please try again  {END}")
          print("Waiting for 2 seconds")
          time.sleep(2)
      countinput += 1
       


    
           

