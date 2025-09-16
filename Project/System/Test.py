#专门用来操作excel表格的python库
import xlrd as xls
excel=xls.open_workbook('../王者荣耀名单.xls')
#选择工作簿,选择第一个
sheet=excel.sheets()[0]
#获取工作簿有多少数据# sheet.nrows代表有几列
print(sheet.nrows)
names=[]
works=[]
for i in range(sheet.nrows):
    names.append(sheet.cell_value(i,0))
    works.append(sheet.cell_value(i,1))
print(names)
print(works)
dic=dict(zip(names,works))