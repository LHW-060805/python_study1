import random as rd
d=''
for i in range(10):
    d+=str(i)
for i in (65,97):
    for j in range(26):
        d+=chr(j+i)
print(d)
print(str(rd.sample(d,10)))
#随机密码

di1=[]
for i in (65,97):
    for j in range(26):
        di1.append(chr(i+j))
di2=[]
for i in range(10):
    di2.append(str(i))
print(di1)
print(di2)

jihe=[]
print("输入你想放进jihe的东西，要求必须是数字：")
s=input()
while s!='':
    jihe.append(eval(s))
    s=input()
print(jihe)

def found(*ij):
    for i in ij:
        if ij.count(i)>1:
            return True
        else:
            return False
print(found(jihe))
