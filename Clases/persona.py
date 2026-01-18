class Persona: # Definir a nuestro constructor
    def __init__(self, nombre, edad): 
        self.nombre = nombre,
        self.edad = edad

    def saludar1(self):
        return("Hola ", self.nombre, ", y mi edad es: ", self.edad)
    
    def saludar2(self):
        return(f"Hola {self.nombre}, y mi edad es: {self.edad}")