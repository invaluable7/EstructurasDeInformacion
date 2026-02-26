
class Orden:
    def __init__ (self, entrada, platofuerte, bebida):
        self.entrada=entrada
        self.platofuerte=platofuerte
        self.bebida=bebida
    
        

class Mesero :
    def __init__ (self):
        pass
        
        
class Cocina:
    def __init__(self):
        pass
     
while True:
    print("___________Restaurante_________________")
    print("1. Cocina")
    print("2. Mesero")
    print("3. salir")
    n=int(input(""))
    ListaOrden=[]
    if n==1:
        cocina=Cocina()
    elif n==2:
        mesero1=Mesero()
        while True:
            print("_____________________________________")
            print("1. Agregar Orden")
            print("2. Editar Orden")
            print("3. Borrar Orden")
            print("_______________________________________")
            n=int(input(""))
            if n==1:
                print("")
                entrada=input("entrada: ")
                platofuerte=input("plato fuerte: ")
                bebida=input("bebida: ")
                orden=Orden(entrada,platofuerte,bebida)
                ListaOrden.append(orden)
            
    elif n==2:
        print(orden)    
        break

    else:
        print ("error")
    
   