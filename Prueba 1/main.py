print("oal gohan")
# ************ LISTAS ************ 
# Declaracion de la lista e imprimir
a = []
print(a)
a  = ["a emilio le gusta el pilin jejej", "rafa es el maduro de la estancia"]
print(a)
print(a[1])

# Modificar listas
a[0] = "todavie le gusta jijijij"
print(a)

# Agregar un nuevo elemento a la lista al final de la lista
a.append("pipipipiip")
print(a)

# Agregar un elemento en la posicion 1
a.insert(1, "khe onda causitas")
print(a)

# Borrar el ultimo elemento de la lista
a.pop()
print(a)

# Borrar un elemento que pasamos como parametro
a.remove("khe onda causitas")
print(a)

# Borrar todo
a.clear()
print(a)
print()
print()
print()

# ************ Funciones ************ 
a = ["Buenos dias solecitos", "Peruanos", "Mamawevo"]
print(a)

# Contar un elemento de la lista
print(a.count("Buenos dias solecitos"))

# Contar todos los elementos de la lista
print(len(a))

# Contar en que posicion esta un elemento
print(a.index("Mamawevo"))

# Ordenar datos numericos
a = [3, 7, 4, 1]
a.sort()
print(a)