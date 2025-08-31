import getpass
pwd = getpass.getpass("Enter Your Password")
if(pwd == "Admin"):
    print("Unlock")
else:
    print("You entered wrong pasword!!")
