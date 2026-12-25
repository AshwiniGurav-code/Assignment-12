##WAP which accepts one number and prints that many numbers starting from 1.

def number():
    n = int(input("Enter a number: "))

    for i in range(1, n + 1):
        print(i,end=" ")

def main():
    number()

if __name__ == "__main__":
    main()


#OUTPUT:
#C:\Users\Win-10\Desktop\Python\Assignment-12>python Assignment-12-Q-4.py
#Enter a number: 5
#1 2 3 4 5