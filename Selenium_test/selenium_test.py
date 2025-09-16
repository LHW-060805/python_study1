from selenium import webdriver
from selenium.webdriver.edge.options import Options #用于设置浏览器
from selenium.webdriver.edge.service import Service #用于管理驱动

# 创建浏览器对象
q1=Options()
# 禁用沙盒模式,扩大系统兼容性问题
q1.add_argument('--no-sandbox')
# 保持明窗状态
q1.add_experimental_option('detach', True)

edge_driver_path = r'D:\python_study1\msedgedriver.exe'
driver = webdriver.Edge(service=Service(edge_driver_path),options=q1)

# 测试打开网页
driver.get("https://www.gongzicp.com/read-7614056.html")
driver.get("https://www.gongzicp.com/")