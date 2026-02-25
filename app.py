#import Animal
from animal import animal
from felino import felino
from zoo import Zoo

ob=animal("Pantera")
ob1=animal("Gato")
gato1=felino("Felino","Leon")
gato2=felino("Felino","tigre")
z1 = Zoo("udec")
z1.addfelino(gato1)
z1.addfelino(gato2)

for x in z1.verGatos():
    print(x)

l1=[10,20,"udec"]
print(l1)

