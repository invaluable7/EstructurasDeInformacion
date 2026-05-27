with open('himnoMAYUS.txt', 'r') as f:
   contenido = f.readlines()
   print(contenido)

print(contenido)    
for linea in range(len(contenido)):
    print(contenido[linea])

#frase="hola mundo"
#lista=frase.split()
#print(lista)


#print(contenido[linea]) 

with open('file.txt', 'w') as f:
    f.write("hola mundo")
    f.write("hola")
    f.write("hol")
