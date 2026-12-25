#WAP which accepts one number and prints its factors.

num = int(input("Input: "))

print(f"The factors of {num} are:")


for i in range(1, num + 1):
   
    if num % i == 0:
        print(i,end=" ")