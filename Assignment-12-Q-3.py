#WAP which accepts two numbers and prints ddition, subtraction, multiplication and division

def operation():
    no1 = int(input("Enter First Number:"))
    no2 = int(input("Enter Second Number:"))

    add = no1 + no2
    print("Addition :", add)

    sub = no1 - no2
    print("Subtraction :", sub)

    mul = no1 * no2
    print("Multiplication :", mul)

    div = no1 / no2
    print("Division :", div)

def main():
    operation()

if __name__ == "__main__":
    main()


#OUTPUT:
#C:\Users\Win-10\Desktop\Python\Assignment-12>python Assignment-12-Q-3.py
#Enter First Number:12
#Enter Second Number:5
#Addition : 17
#Subtraction : 7
#Multiplication : 60
#Division : 2.4