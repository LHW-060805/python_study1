f=open('../新建 文本文档 (2).txt', 'r', encoding='utf-8')
d={}
for i in f.readlines()[1:]:
    if i.strip('\n')!='':
        lt=i.strip('\n').split(',')
        z,x,c=lt[1],lt[2],lt[3]
        d[z]=[x,c]
        print(lt)
print(d)
while True:
    name = input('请输入星座：')
    if name not in d:
        print('error')
    else:
        x1,c1=x[0],c[1]
        print('你的星座{}的生日为{}-{}'.format(name,x1,c1))
        break
f.close()
print(f"nihao{d}")

'''f=open('新建 文本文档.csv','r',encoding='utf-8')
print(f.readlines(),end='\n\n')'''