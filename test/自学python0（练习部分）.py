def  isOdd(num):
    if type(num)==int:
        if num%2 !=0:
            return False
        else:
            return True
    else:
        return  'error'
def isNum(num):
    try:
        a=eval(num)
        if type(a) is str:       #身份运算符
            return True
        else:
            return False
    except:
        return '不是字符串'
def multi(*t):
    s=1
    for i in t:
        s=s*i
    print(s)
def isPrime1(num):
    try:
        a=int(num)
        for i in range(2,a):
            if a%i==0:
                print('False')
                break
            else:
                print('True')
    except:
        if type(num)==str:
            print('error')
def isPrime2(num):
    if type(num)==int:
        for i in range(2,num):
            if num%i==0:
                return False
            else:
                return True
    else:
        return 'error'
# for i in range(100):
#     if isPrime2(i):
#         print(i ,end='')

multi(2,24,5)