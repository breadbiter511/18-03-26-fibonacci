number = int(input("WHAT FACTORIAL NUMBER DO YOU WANT "))
def fibbonaccifractoirial (number):
    result = 1
    for i in range(1,number + 1):
        result = result * i
    print(result)

fibbonaccifractoirial(number)