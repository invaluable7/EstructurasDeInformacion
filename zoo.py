class Zoo:
    def __init__ (self,nombre):
        self.nombre=nombre
        self.listaGatos=[]
    def addfelino(self,gato):
        self.listaGatos.append(gato)
        
    def verGatos(self):
        return self.listaGatos
    
        
        