import sys
import os

while True :
        user_input  =  int(input("1 for add, 2 for sub, 3 for multiply 4 for exist"))

        if  user_input==1:
            print("Adition")
        elif  user_input==2:
            print("Sub")
        elif  user_input==3:
            print("Multiply")
        elif  user_input==4:
            print("Exit")
            #sys.exit()
            os._exit(0)
        else:
            print("non  of above")

    