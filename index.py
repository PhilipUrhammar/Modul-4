# Test området


# 1. Läs om indentering i Python (läs om Python syntax - länk ovan)

# 2. Gör ett program som väntar på inmatning och om man skriver q så slutar programmet annars skriver den ut vad man skrev (fixad)
print("Skriv vad du vill att programmet ska repetera och tryck på Q för att avsluta programmet")


while True:
    text = input("")
    if text == 'q':
        print("Programmet avslutas.")
        break
    else:
        print(f"Du skrev: {text}")


# 3. Skriv ut något som användaren skriver in 10 gånger med kommandon input() & for loop (fixad)
print("Skriv vad du vill att programmet ska repetera 10 gånger")
repeat = input("")
for i in range(10):
    print(repeat)


# 4. Skriv ut samtliga heltal mellan 1 och 10
print("Skriver ut alla heltal mellan 1 till 10...")
heltalen = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
for x in heltalen:
    print(heltalen)



# 5. Skriv ut samtliga heltal mellan 1 och y
print("Programmet skriver ut samtliga heltal mellan 1 och vad du väljer")
y = int(input())

for i in range(1,y):
    print(i)
    if i < 1:
        break


# 6. Gör ett program som skriver ut gångertabeller med nästlade for-loopar
from re import X
print("Programmet skriver ut gångertabellen upp till 12 med nästlade for-loopar...")
for table in range(1,13):
    for factor in range(11):
        print(f"{table} * {factor} = {table*factor}")


# 7. Skapa ett program som manuellt (ej med **) upphöjer ett tal med for-loop ÖVERKURS
def upphöjt_tal(tal, exponent):
    result = 1
    for _ in range(exponent):
        result *= tal
    return result
tal = int(input("Ange talet du vill att programmet ska upphöja: "))
print(f"{tal}^2={upphöjt_tal(tal, 2)}")