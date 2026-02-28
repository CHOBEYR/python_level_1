import os

try:
    file_name = "temp.txt"
    num = 0
    with open(file_name,  "r+")  as f:
        content  =  f.read()
        print(content)
    if num == 0:
        #raise Exception("Personal message")   
        raise ZeroDivisionError("Denominator is zero") 

        cal =100/num
except FileNotFoundError as e:
    print("File Not Found", e)
    print("Current Location ", os.getcwd())
    print("File name selected Current Location ", file_name)
except TypeError:
    print("something  else Not Found")
except ZeroDivisionError as  e:
    print("Denominator zero ",e)
except Exception as e:
    print(e, type(e))



################################# try ->> except -->else ->>finallly


# value = int(input("Enter a  value "))

# def add(val1=0,val2=0):
#     try:
#         return val1+val2
#     except NameError:
#         print("Raised Excception")
#         return val1+ int(val2)
#     except:
#         print("Something Other Excception")

# print(add(100,value))
print("Must be print")