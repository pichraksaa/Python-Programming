"""car= {
    'brand',
    'color',
    'model'
}
brand = "Ford"
color = "Red"
Model = "ranger"
fromkey = dict.fromkeys(brand)
fromkey1 = dict.fromkeys(color)
fromkey2 = dict.fromkeys(Model)
print(fromkey,fromkey1,fromkey2)"""

car = {
    "brand":"ford",
    "color":"red",
    "Model":"ranger"
}
value = car.get("Model")
print(value)
logKeyofDic = car.keys()
print(logKeyofDic)
ModelRanger = car.popitem()   #Cut
print("Ater Cut:",ModelRanger)