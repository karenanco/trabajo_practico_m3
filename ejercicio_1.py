# Ejercicio 1

while True:
    try:
        num = int(input("Ingrese un número entre 1 y 100: "))
        
        if num < 1 or num > 100:
            print("Error: El número debe estar entre 1 y 100. Intente de nuevo.")
            continue 
            
        if num % 2 == 0:
            print(f"Usted ha ingresado un número par y los números pares siguientes son:")
            for i in range(num + 2, 101, 2):
                print(i, end=" ")
        else:
            print(f"Usted ha ingresado un número impar y los números impares siguientes son:")
            for i in range(num + 2, 100, 2):
                print(i, end=" ")
        
        print() 
        break 
        
    except ValueError:
        print("Por favor, ingrese un número entero válido.")