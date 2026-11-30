def separador_simple(): #Estoy definiendo una funcion
    print("-"*25)
#Desde una terminal funcionaria asi
print("encima de la linea") #Sale primero este print
separador_simple() #Luego salen las lineas
print("bajo la linea") #Y luego este print

#Tambien puedo definir funciones con parametros
def separador(longitud): #El parametro es llamado longitud
    print("-"*longitud) #los separadores se multiplican por el numero establecido en el parametro

separador(5) #Salen 5 separadores
separador(10) #Salen 10
tam = 15
separador(tam) #Salen 15
separador(tam*2) #Salen 30

#Se pueden tener funciones con multiples parametros
def imprime_linea(caracter, longitud): #Imprime una linea con un caracter repetido un numero de veces
    print(caracter*longitud)
imprime_linea("*", 5) #Imprime * un total de 5 veces
#Tambien se puede cambiar el orden de los parametros
imprime_linea(longitud=10, caracter="&")

#Las funciones pueden incluir otras funciones dentro
def imprime_cabecera(titulo):
    imprime_linea("+",10)
    print(titulo)
    imprime_linea("-",10)
imprime_cabecera("Latencias")

# función que DEVUELVE COMO RESULTADO la suma de valores de una lista
def sumaLista(lista):
    suma = 0
    for x in lista:
        suma += x   # suma = suma + x
    return suma 
ventas = [1,2,3,4,5]
print("suma: ", sumaLista(ventas)) #La lista de ventas se suma y su valor se guarda temporalmente en sumaLista(ventas)
ventasTotales = sumaLista(ventas) #La suma de ventas se guarda aqui
print("ventas:", ventas) #Sigue saliendo la lista original
print("ventasTotales:", ventasTotales) #Sale el resultado que es 15

# función que DEVUELVE COMO RESULTADO la media USANDO LA FUNCIÓN sumaLista 
def media(lista):
    media = sumaLista(lista)/len(lista)
    return media

edades = [23, 46, 56, 72, 12, 34]
print("edades:", edades)
print("sumaLista(edades):", sumaLista(edades))
print("media(edades):", media(edades))