temperature = int(input("Enter Classsify temperature : "))
if(temperature < 0):
    print("Freezing")
elif(temperature >= 0 and temperature <= 15):
    print("Cold")
elif(temperature > 15 and temperature <= 25):
    print("Moderate")
elif(temperature > 25 and temperature <= 35):
    print("Hot")
else :
    print("Very Hot!!")