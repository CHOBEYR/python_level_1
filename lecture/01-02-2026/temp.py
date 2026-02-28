
try:
    with open("temp2.txt",  "r+")  as f:
        content  =  f.read()
        print(content)
except FileNotFoundError:
    print("File Not Found")
except NameError:
    print("something  else Not Found")

# with open("temp2.txt",  "r+")  as f:
#         content  =  f.read()
#         print(content)



################################# try ->> except -->else ->>finallly


value = int(input("Enter a  value "))

def add(val1=0,val2=0):
    try:
        return val1+val2
    except NameError:
        print("Raised Excception")
        return val1+ int(val2)
    except:
        print("Something Other Excception")

print(add(100,value))
print("Must be print")