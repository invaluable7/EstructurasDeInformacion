
class Orden:
    def __init__ (self, entrada, platofuerte, bebida,mesa):
        self.entrada=entrada
        self.platofuerte=platofuerte
        self.bebida=bebida
        self.mesa=mesa
    
        

class Mesero:
    def __init__ (self):
        pass
        
        
class Cocina:
    def __init__(self):
        pass
    
    def MostrarOrdenes (self,ListaOrden):
        for orden in ListaOrden:
            print("___________________________")
            print("Mesa:", orden.mesa)
            print("Entrada:", orden.entrada)
            print("Plato fuerte:", orden.platofuerte)
            print("Bebida:", orden.bebida)
            print("_________________________")

     
     
ListaOrden=[]

while True:
    print("___________Restaurante_________________")
    print("1. Cocina")
    print("2. Mesero")
    print("3. salir")
    n=int(input(""))
    
    if n==1:
        cocina=Cocina()
        cocina.MostrarOrdenes(ListaOrden)
    elif n==2:
        mesero1=Mesero()
        while True:
            print("_____________________________________")
            print("1. Agregar Orden")
            print("2. Editar Orden")
            print("3. Borrar Orden")
            print("4. Atras")
            print("_______________________________________")
            n=int(input(""))
            if n==1:
                mesa=int(input("ingresa el numero de la mesa: "))#agregar 
                while True:
                    
                    print("______________________________________")
                    print(" 1-Crema de champiñones\n 2-Dedos de queso\n 3-Sopa de verduras")
                    
                    while True:
                        ent=int(input("entrada: "))
                        if  ent==1:
                            entrada="Crema de champiñones"
                            break
                        elif ent==2:
                            entrada="Dedos de queso"
                            break
                        elif ent==3:
                            entrada="Sopa de verduras"
                            break
                        else:
                            print("codigo invalido")
                    print("______________________________________")
                    print(" 1-Hamburguesa especial de la casa\n 2-Arroz con pollo\n 3-Chuleta de cerdo")
                    
                    while True:
                        pla=int(input("plato fuerte: "))
                        if  pla==1:
                            platofuerte="Hamburguesa especial de la casa"
                            break
                        elif pla==2:
                            platofuerte="Arroz con pollo"
                            break
                        elif pla==3:
                            platofuerte="Chuleta de cerdo"
                            break
                        else:
                            print("codigo invalido")
                    print("______________________________________")
                    print(" 1-Limonada\n 2-Jugo de fresa\n 3-Gaseosa")
                    
                    while True:
                        beb=int(input("bebida: "))
                        if  beb==1:
                            bebida="Limonada"
                            break
                        elif beb==2:
                            bebida="Jugo de fresa"
                            break
                        elif beb==3:
                            bebida="Gaseosa"
                            break
                        else:
                            print("codigo invalido")
                    orden=Orden(entrada,platofuerte,bebida,mesa)
                    ListaOrden.append(orden)
                    
                    
                    print("orden guardada")
                    
                    continuar=input("¿Agregar otra orden para esta mesa? (s/n): ")
                    if continuar.lower()!="s":
                         break
            
            elif n==4:
                break       
                    
                    
            
    
    else:
        print ("error")
    
   