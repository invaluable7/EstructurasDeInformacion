class Nodo:
    def __init__(self,cafe):
        self.cafe=cafe
        self.siguiente=None
        self.anterior=None


class Cafe:
    def __init__(self, despulpado, lavado, secado):
        self.despulpado = despulpado
        self.lavado = lavado
        self.secado = secado
        
        self.cabeza=None
        self.cola=None

    def LlenarLista(self,cantidadCafe):
        while cantidadCafe > 0:
            cantidadCafe -= 1
            CafeActual = Nodo(Cafe(False,False,False))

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



def Despulpado(cafe):
    cafe.despulpado=True

def Lavado(cafe):
    cafe.lavado=True

def Secado(cafe):
    cafe.secado=True


# MAIN
cantidadCafe = int(input("Ingrese la cantidad de bultos de cafe: "))

lista = Cafe(False, False, False)
lista.LlenarLista(cantidadCafe)

actual = lista.cabeza
cont = 0

while cont < cantidadCafe:
    print(f"\n Café {cont+1}")

    Despulpado(actual.cafe)
    print(" Despulpado...")

    Lavado(actual.cafe)
    print(" Lavado...")

    Secado(actual.cafe)
    print(" Secado...")

    actual = actual.siguiente
    cont += 1

print("\n FIN")