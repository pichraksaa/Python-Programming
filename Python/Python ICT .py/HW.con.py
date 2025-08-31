RED = "\033[0;31m"
GREEN = "\033[0;32m"        #ANSI Color
BLUE = "\033[0;34m"
END = "\033[0m"
print("="*20,"Calculate Total Score of Student at ICT","="*20)
print(f"{GREEN}If Enter Number is Greater Than 50 , Program will exist!{END}")
python = int(input("Enter Python Score : "))
if(python > 50):
    print(f"{RED}Typing Number is Greater than 50{END}")
    exit()
java = int(input("Enter Java Score :"))
if(java > 50):
    print(f"{RED}Typing Number is Greater than 50{END}")
    exit()
NextJs = int(input("Enter NextJs Score : "))
if(NextJs > 50):
    print(f"{RED}Typing Number is Grater Than 50{END}")
    exit()
total_score = python + java + NextJs
print("Total Score =",total_score)
if(total_score<50 ):
    print("Regret!! Student fail the exam!!")
elif(total_score>=50 and total_score<=70):
    print("Student Pass exam!")
elif(total_score>70 and total_score<=100):
    print("Congratulation!! Student pass exam and get good result.\n Student can get Cado.\n \t Example: Book, Pen, Bag")
else:
    print("="*20 ,"Sorry! System not found!!" ,"="*20)