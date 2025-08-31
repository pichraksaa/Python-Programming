# catch this error for input can input again
while True :
    try :
        x = int(input("input number : "))
    except :
        print("Something Went Wrong!! Please Try again!! \n <You can input only integer>")
    finally :
        print("Sucessfully")
 
