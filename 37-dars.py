dict_name = {
    key:value,
    key:value
}
person = {
    "firstname":"Rahmatjon",
    "lastname":"Komiljonov",
    "age":15,
    "school":"bagat PS"
}
print(person)
print(type(person))
print(person["firstname"])
print(f"{person["firstname"]}ning yoshi {person["age"]}")
person["age"]=16
print(person)
print(len(person))
from idlelib.colorizer import prog_group_name_to_tag

thisdict = {
  "brand": "Ford",
  "electric": False,
  "year": 1964,
  "colors": ["red", "white", "blue"]
}

print(thisdict)
print(thisdict["colors"])
ranglar=thisdict["colors"]
print(ranglar[1])
bilolbek=dict(age=15, height=185, school="bagatPS", hobby="game")
print(bilolbek)

print(bilolbek.get("height"))
print(bilolbek.keys())
bilolbek["class"]="7-A"
print(bilolbek)
print(bilolbek.values())

thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}

x = thisdict.items()

print(x)
print(thisdict)

thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
if "color" in thisdict:
  print("Yes, 'model' is one of the keys in the thisdict dictionary")
print("color" in thisdict)
thisdict =	{
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
thisdict.pop("model")
print(thisdict)
