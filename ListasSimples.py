class Nodo:
    def __init__(self,dato):
        self.dato=dato
        self.siguiente=None
        
a=Nodo(100)
b=Nodo(10)

a.siguiente=b
b.siguiente=None



class Lista:
    def __init__(self):
        self.primero=None
    
    def Agregar(self,dato):
        nuevo=Nodo(dato)
        if self.primero==None:
            self.primero=nuevo 
            
        else:
            actual=self.primero
            while actual.siguiente:
                actual=actual.siguiente
            actual.siguiente=nuevo 
            
            
    def Mostrar (self):
        actual=self.primero
        while actual:
            print(actual.dato)
            actual=actual.siguiente
            
    def eliminar(self, dato):
         actual = self.primero
         anterior = None

         while actual:
             if actual.dato == dato:
                
                 if anterior is None:
                     self.primero = actual.siguiente
                 else:
                     anterior.siguiente = actual.siguiente

                 print("Dato eliminado:", dato)
                 return

             anterior = actual
             actual = actual.siguiente

         print("Dato no encontrado")

        
        
