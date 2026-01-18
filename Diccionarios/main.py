# ***** DICCIONARIO *****

# Crear y mostrar diccionarios
a = {}
print(a)
# clave - valor
a = {
    "Nombre":"Cachetes",
    "Edad":13,
    "Domicilio":"Avenida el cerro 14",
    "Telefono":"4272778488"
}
print(a)
print(a["Nombre"])

# Modificar un valor del diccionario
a["Edad"]=34
print(a)

# Borrar un elemento del diccionario
del a["Domicilio"]
print(a)

# Borrar ele elemento que pasamos como parametro
a.pop("Edad")
print("Borrar la edad ", a)

# Borrar el ultimo elemento
a.popitem()
print("Borrar el ultimo elemento ", a)

# Agregar un elemento al diccionario
a["Titulo"] = "Travestis de San Juan"
print(a)

# Entrega las claves
a.keys()

# Entrega los valores
a.values()

# Entrega clave - valor
a.items()

#print(a.keys())
for clave in a.keys():
    print(clave)

for valor in a.values():
    print(valor)

for clave, valor in a.items():
    print(clave, " - ", valor)

b = [
    {
    "Nombre":"Cachetes",
    "Edad":13,
    "Domicilio":"Avenida el cerro 14",
    "Telefonos":["4272778488","444444444"]
    },
    {
    "Nombre":"Emilio",
    "Edad":19,
    "Domicilio":"Avenida el cerro 15",
    "Telefono":"427427427"
    },
    {
    "Nombre":"Tilin",
    "Edad":777,
    "Domicilio":"Avenida el cerro 16",
    "Telefono":"88888888"
}
]
print(b)

# Agregar un diccionario mas a la lista
b.append({
    "Nombre":"Newton",
    "Edad":878786454,
    "Domicilio":"Avenida PErU",
    "Telefono":"1111111111"
})
print(b)

# Agregar un elemento a Newton


# Borrar el ultimo elemento del arreglo


# Modificar la edad de Newton


# Mostrar el segundo telefono de Cachetes
