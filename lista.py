frutas = ["manzana", "banana", "Naranja", "uva"]
for fruta in frutas:
    print(f'Nombre: {fruta}')

results = list([1, 2, 3, 4, 5])
for result, fruta in zip(results, frutas):
    print(f'Fruta: {result}, La fruta llego fresca: {fruta}')


