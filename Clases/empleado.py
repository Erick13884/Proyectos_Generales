from persona import Persona

class Empleado(Persona):
    def __init__(self, puesto, salario, nombre, edad):
        super().__init__(nombre, edad) # Mandar a traer los atributos de la clase padre
        self.puesto = puesto
        self.salario = salario

    def mostrar_datos(self):
        return f"""
Nombre: {self.nombre}
Edad: {self.edad}
Puesto: {self.puesto}
salario: {self.salario}
"""