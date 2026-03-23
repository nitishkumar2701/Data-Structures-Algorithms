def linear_search(targetArray,targetValue):
    for i in range(len(targetArray)):
        if(targetArray[i]==targetValue):
            return i
    return -1

res = linear_search([56,98,12,0,76,32,99],56)

if res!=-1:
    print(f"The value found at the index {res}")
else:
    print("The value not found")