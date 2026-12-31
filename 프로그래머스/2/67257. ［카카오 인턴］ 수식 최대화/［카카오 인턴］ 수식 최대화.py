from itertools import permutations

operators = ["+","-","*"]

def getArray(expression):
    arr = []
    num = 0
    for c in expression:
        if c in operators:
            arr.append(num)
            num = 0
            arr.append(c)
        else:
            num = num*10 + int(c)
    arr.append(num)
    return arr

def getResult(arr,case):
    arr = arr.copy()
    for op in case:
        arr = getCalc(arr,op)
    return abs(arr[0])

def getCalc(arr,op):
    ops = {"+": lambda a,b: a+b,
            "-": lambda a,b: a-b,
            "*": lambda a,b: a*b
          }
    i = 0
    while i < len(arr):
        if arr[i]==op:
            arr[i+1] = ops[op](arr[i-1],arr[i+1])
            del arr[i]
            del arr[i-1]
        else:
            i+=1
    
    return arr


def solution(expression): 
    arr = getArray(expression)

    result = 0
    for case in permutations(operators):
        result = max(result,getResult(arr,case))
        
    return result
    
    