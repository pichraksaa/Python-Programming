text = "Do You like something"
print("Original text : ",text)
print(f"Convert to Uppercase : {text.upper()}")
print(f"Convert to Lowercase : {text.lower()}")
print(f"Using Replace:",text.replace("something","apple"))
print(f"Find Index:",text.find("Y"))
print(text.split(","))
mylist = ["Java","C++","C#","Python"]
print("==>".join(mylist))