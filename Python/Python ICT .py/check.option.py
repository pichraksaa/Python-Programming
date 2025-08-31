road = "=============Do You Wanna go ?================="
option1 = "1-Phnom Penh => Battambong"
option2 = "2-Phnom Penh => PreyVeng"
option3 = "3-Phnom Penh => Kampong Chhnang"
print(road)
print(f"{option1}\n{option2}\n{option3}")
while True :
    inputOption = input("Please input One Option : ")
    if inputOption == "1" :
        print("="*40)
        print("Battambong 248Km")
        print("4.5h")
        print("Ticket Price 10$")
        print("Thank You !!!")
    elif(inputOption == "2") :
         print("="*40)
         print("PreyVeng 90Km")
         print("2.5h")
         print("Ticket Price 8$")
         print("Thank You !!!")
    elif(inputOption == "3") :
         print("="*40)
         print("Kampong Chhnang 91Km")
         print("2.5h")
         print("Ticket Price 7$")
         print("Thank You !!!")
    else :
         exit