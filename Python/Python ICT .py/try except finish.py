try:
    print(10)
except:
    print("Something went wrong")
else:
    print("Code no error")
finally:
    print("Print show : try and finally")

#handle error
var = "Hello try except"
try:
    print(hello)
except:
    print(var)
finally:
    print("Print show : except and finally")

from module import *
try :
    message_one(var)
except:
    message_one()
else:
    print("Code no error")
finally:
    message_third()