usuario1 = {"nombre": "Maria", "edad": 30, "ciudad": "Madrid", "profesion": "Ingeniera"}
usuario2 = {"nombre": "Juan", "edad": 28, "ciudad": "Ciudad de Mexico", "profesion": "Arquitecto"}
usuario3 = {"nombre": "Ana", "edad": 22, "ciudad": "Lima", "profesion": "Medica"}
usuario4 = {"nombre": "Luis", "edad": 35, "ciudad": "Santiago", "profesion": "Abogado"}
usuario5 = {"nombre": "Sofia", "edad": 27, "ciudad": "Bogota", "profesion": "Ingeniera"}
# Acceder un valor
return_nombre = usuario1["nombre"]
# Modificar un valor
usuario1["edad"] = 25
# Añadir un nuevo par
usuario1["profesion"] = "Desarrollador"

# Usar el metodo get() para evitar errores si la clave no existe
email = usuario1.get("email", "No se encontró el email")

for clave, valor in usuario1.items():
    print(f'{clave}: {valor}')

Diccionario = [usuario1, usuario2, usuario3, usuario4, usuario5]
for usuario in Diccionario:
    print(f'Nombre: {usuario["nombre"]}, Edad: {usuario["edad"]}, Ciudad: {usuario.get("ciudad")}, Profesion: {usuario.get("profesion")}')

results = list([1, 2, 3, 4, 5, 6])
for result, usuario in zip(results, Diccionario):
    print(f'Usuario: {result}, Nombre: {usuario["nombre"]}, Edad: {usuario["edad"]}, Ciudad: {usuario.get("ciudad")}, Profesion: {usuario.get("profesion")}')

print(usuario5["nombre"])
