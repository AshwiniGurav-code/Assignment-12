#WAP which accepts one character and checks whether it is vowel or consonant.

def vowelOrConsonant():
    x= input("Input:")
    if (x == 'a' or x == 'e' or
        x == 'i' or x == 'o' or x == 'u'):
        print("Output: Vowel")
    else:
        print("Output: Consonant")

def main():
    vowelOrConsonant()

if __name__ == "__main__":
    main()


#OUTPUT:
#C:\Users\Win-10\Desktop\Python\Assignment-12>python Assignment-12-Q-1.py
#Input:a
#Output: Vowel

