import time
while True:   
    try:
        n=int(input("Cuanto va a durar la cuenta regresiva: "))
        if n<0:
            print("ingresa un numero positivo")
        else:
            break
    except :
       print("Ingrese un numero valido")

def Cuenta (n):
    if n!=0:
        print(n)
        time.sleep(1)
        n=n-1
        Cuenta (n) #se llama a si misma #
    else:
        return

Cuenta(n)
print ("TIEMPO!!")
