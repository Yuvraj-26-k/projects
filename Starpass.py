print("-" * 35)
print("STARPASS V1.1".center(35))
print("-" * 35)


print("Welcome to Starpass, a password generator and strength checker tool.")
print("1. Generate a password")
print("2. Check the strength of a password")
choice=int(input("Enter your choice (1 or 2):"))


 
def generate_pass():
    import random
   
    length=int(input("Enter the length of the password:"))
    char="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890!@#$%^&*()_+"
    password=""
    
    for i in range(length):
        password+=random.choice(char)
    return password


def strength():
    special_char="!@#$%^&*()_+{}[]"
    mk1=str(input("Enter your password to check it's strength:"))
    upper=False
    digit=False
    special=False
       
    for i in mk1:
           if i.isupper():
               upper=True
               if i.isdigit():
                   digit=True
                   if i in special_char:
                       special=True
                       if len(mk1)>=8 and upper and digit and special:
                           print("Strong Password!")
                       else:
                           print("Weak password!")
                           if len(mk1)<8:
                               print("[*] Password must be atleast 8 characters Long!")
                               if not upper:
                                   print("[*] Password must have atleast 1 uppercase Letter!")
                               if not digit:
                                   print("[*] Password must have atleast 1 digit!")
                               if not special:
                                   print("[*] Password must have atleast 1 special character!")

                                   
if choice==1:
    x=generate_pass()
    
    print("Your generated password is:", x)

elif choice==2:
    y=strength()
    print("Your password strength is:", y)

else: 
    print("Invalid choice! Please enter 1 or 2.")