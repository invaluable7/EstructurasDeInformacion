animales={
    "mamifero":"vaca",
    "ave":"gallina",
    "animal":{
        "pez":"pescado",
        "ave":"gallina",
        "mamifero":"vaca",
        },
    
}
frutas=dict()

#print(animales["animal"])
#print(animales.get("animal"))

for v in animales.values():
    print(v)
print()
for v in animales.keys():
    print(v)
print()
for v in animales.items():
    print(v)