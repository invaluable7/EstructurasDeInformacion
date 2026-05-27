#1. Diga cuantas lienas tiene el *archivo* del himno nacinal
#2. Genere un archivo nuevo con las n primeras líneas del archivo del himno nacional. Conviertalo a mayuscula.
#3. Solicite un número al usuario e imprima hasta esa línea. Cuantas vocales hay en ese fragmento.

print("Parte uno:")
with open('himno_nal.txt', 'r') as archivo:
    lineas=len(archivo.readlines())
print("el archivo tiene ",lineas," líneas")


print("Parte dos:")
n=int(input("las primeras..."))


with open('himno_nal.txt', 'r') as archivo:
    with open('himnoMAYUS.txt', 'w') as f:
        i=0
        for linea in archivo:
            if i<=n:
                f.write(linea.upper().strip()+"\n")
            i+=1
    

print("Parte tres:")
l=int(input("hasta que linea? "))

with open('himno_nal.txt', 'r') as archivo:
    vocales="aeiouAEIOU"
    contVocales=0
    j=0
    for linea in archivo:
        if j<=n:
            for letra in linea:
                if letra in vocales:
                    contVocales+=1
        j+=1

print("hay ",contVocales," vocales en el fragmento")