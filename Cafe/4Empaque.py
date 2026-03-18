import random   

class Nodo:
    def __init__(self,cafe):
        self.cafe=cafe
        self.siguiente=None
        self.anterior=None


class Cafe:
    def __init__(self, peso, sellar, etiqueta):
        self.peso = peso
        self.sellar = sellar
        self.etiqueta = etiqueta
        
        self.cabeza=None
        self.cola=None

    def LlenarLista(self,cantidadCafe):
        while cantidadCafe > 0:
            cantidadCafe -= 1
            CafeActual = Nodo(Cafe(0,False,None))

            if self.cabeza is None:
                self.cabeza = CafeActual
                self.cola = CafeActual
                self.cola.siguiente = self.cabeza
                self.cabeza.anterior = self.cola
            else:
                self.cola.siguiente = CafeActual
                CafeActual.anterior = self.cola
                self.cola = CafeActual
                self.cola.siguiente = self.cabeza
                self.cabeza.anterior = self.cola


def Peso(cafe):
    cafe.peso = random.randint(490, 510)
    print(f"Peso real: {cafe.peso} gramos")

def Sellar(cafe):
    cafe.sellar = True
    
def Etiqueta(cafe):
    cafe.etiqueta = random.choice(["Arabica ", "Robusta", "Libérica y Excelsa"])
    print(f"Es cafe: {cafe.etiqueta}")
    
cont=0
cantidadCafe = int(input("Ingrese la cantidad de libras de cafe a producir: "))

lista = Cafe(0, False, None)
lista.LlenarLista(cantidadCafe)

actual = lista.cabeza
cont = 0

while cont < cantidadCafe:
    print(f"\n Libra de café {cont+1}")

    Peso(actual.cafe)
    
    
    Sellar(actual.cafe)
    print("Sellado...")
  
    
    Etiqueta(actual.cafe)
  
    

    actual = actual.siguiente
    cont += 1

print("\n FIN")