from animal import animal

class felino (animal):
    def __init__(self, nombre, especie):
        super().__init__(nombre)
        self.especie=especie
        
    def getespecie(self,especie):
        return especie