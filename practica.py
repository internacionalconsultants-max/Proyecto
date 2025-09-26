nombre, apellido, alias, edad= "ariel", "romero", "neo", 29
print("me llamo:", nombre,apellido,"me dicen profesionalmente", alias, "y tengo",edad,"años")




name= input('¿cual es tu nombre? ')
age=input('¿cuantos años tienes? ')
print(name)
print(age)


 
print("hola " * int(2.5*2))  #la variable no se puede multiplicar por un decimal pero si por un entero asi que convertimos la variable en un entero


mi_lis= [2, 5, 7 , 9]              # lista normal
mi_lis= list ('hola')    #concatena todos los elementos en una lista


mi_lis.append(2) #Agrega un elemento a la lista
mi_lis.insert(2, 2)# añade un elemento a la lista en la posicion que yo elija
mi_lis[1] = 2 #este metodo modifica la variable dentro de la listami_lis[1:3] #hace una sub lista 
print(mi_lis)



mi_lis.reverse() #imprime la lista en orden contrario
#mi_lis.sort()#ordena la lista de menor a mayor, o alfabeticamente de "a"--"z"


mi_lis.remove(2)#remueve el elemento nombrado en este caso "2"
mi_lis.pop ()#remueve el ultimo elemento de la lista pero se puede seleccionar el lugar si es necesario
del mi_lis[2]             #remueve el elemento seleccionado por indice de la lista.. ej 0,1,2 etc.
#mi_lis.clear() #ELIMINA LA LISTA PAPA
print(mi_lis)