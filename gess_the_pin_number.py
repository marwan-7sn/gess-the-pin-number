import random
print("""🅶🅴🆂🆂 🆃🅷🅴 🅿🅸🅽 🅽🆄🅼🅱🅴🆁
""")
pin_number=int(input("inter the 4 digit PIN number \n"))
correct_pin_number=random.randint(1000,9000)
if len(str(pin_number))<4 or  len(str(pin_number))>4 :
    print("please enter 4 digit number")
    print(f"the correct password is {correct_pin_number}")
elif pin_number==correct_pin_number :
        print("the pin number is correct")
else :
        print("incorrect pin number ❌ ")
        print(f"the correct password is {correct_pin_number}")





        




        