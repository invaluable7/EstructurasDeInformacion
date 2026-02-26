class Nodo:
    def __init__(self,dato):
        self.dato=dato
        self.siguiente=None
        self.anterior=None
class Lista:
    def __init__(self):
        self.cabeza=None
        self.cola=None
    
    def adicionar(self,dato):
        nuevo=Nodo(dato)
        if self.cabeza==None:
            self.cabeza=nuevo
            self.cola=nuevo
        else:
            self.cola.siguiente=nuevo
            nuevo.anterior=self.cola
            self.cola=nuevo
    def mostrarAdelante(self):
        actual=self.cabeza
        while actual:
            print(actual.dato)
            actual=actual.siguiente
    def mostrarAtras(self):
        actual=self.cola
        while actual:
            print(actual.dato)
            actual=actual.anterior
            
    def buscar(self, dato):
        actual = self.cabeza
        posicion = 0
    
        while actual:
            if actual.dato == dato:
                print("Dato encontrado en la posición:", posicion)
                return actual  # retorna el nodo encontrado
            
            actual = actual.siguiente
            posicion += 1
    
        print("Dato no encontrado")
        return None