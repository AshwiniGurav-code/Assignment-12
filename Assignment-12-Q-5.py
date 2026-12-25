#WAP which accepts one number and prints that many numbers in reverse order.

def revnum():
    n = int(input("Enter a number: "))

    for i in range(n, 0, -1):
        print(i, end=" ")

def main():
    revnum()

if __name__ == "__main__":
    main()
  
#OUTPUT:
#C:\Users\Win-10\Desktop\Python\Assignment-12>python Assignment-12-Q-5.py
#Enter a number: 5
#5 4 3 2 1
#C:\Users\Win-10\Desktop\Python\Assignment-12>