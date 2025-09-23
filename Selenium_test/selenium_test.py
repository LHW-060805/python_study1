#
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.edge.options import Options
# from selenium.webdriver.edge.service import Service
# import time
#
# from selenium.webdriver.support.wait import WebDriverWait
#
#
# # class main:
# #     def __init__(self):
# #         # 创建浏览器对象
# #         q1=Options()
# #         # 禁用沙盒模式,扩大系统兼容性问题
# #         q1.add_argument('--no-sandbox')
# #         # 保持明窗状态
# #         q1.add_experimental_option('detach', True)
# #
# #         设置测试窗口的代码
# #         edge_driver_path = r'D:\python_study1\msedgedriver.exe'
# #         driver = webdriver.Edge(service=Service(edge_driver_path),options=q1)
# #         return driver
# # if __name__ == '__main__':
# #     main()
#
#
# p1 = Options()
# p1.add_argument('--no-sandbox')
# p1.add_experimental_option('detach', True)
# edge_driver_path = r'D:\python_study1\msedgedriver.exe'
# driver = webdriver.Edge(service=Service(edge_driver_path), options=p1)
# driver.get("https://m.gongzicp.com/login/signin")
# # driver.maximize_window()
# # driver.find_element(By.ID,'el-id-2060-7').send_keys('13414646629')
# # 这个看情况选择，有些网站没有这样的name
#
# # driver.find_element(By.XPATH, "//input[@placeholder='请输入密码']").send_keys('13414646629')
# # //input：在整个页面中查找所有<input>标签
# # [@placeholder='请输入密码']：筛选出placeholder属性值为 "请输入密码" 的元素
# driverID=driver.find_element(By.XPATH,"//input[@placeholder='请输入手机号']")
# driverID.send_keys("13414646629")
# time.sleep(3)
# driverID.clear()
# time.sleep(3)
# driverID.send_keys("13414646629")
#
# driverPAS=driver.find_element(By.XPATH, "//input[@placeholder='请输入密码']")
# driverPAS.send_keys('ALLEN060805')
# time.sleep(3)
# driverPAS.clear()
# time.sleep(3)
# driverPAS.send_keys('ALLEN060805')
#
# driver.find_element(By.CSS_SELECTOR,"button.el-button el-button--primary el-button--large is-disabled cp-login-btn").click()



from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.options import Options
from selenium.webdriver.edge.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# 配置浏览器选项
p1 = Options()
p1.add_argument('--no-sandbox')
p1.add_experimental_option('detach', True)
edge_driver_path = r'D:\python_study1\msedgedriver.exe'
driver = webdriver.Edge(service=Service(edge_driver_path), options=p1)
driver.get("https://m.gongzicp.com/login/signin")

# 创建显式等待器（最长等待10秒）
wait = WebDriverWait(driver, 10)

try:
    # 处理手机号输入
    driverID = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//input[@placeholder='请输入手机号']"))
    )
    driverID.send_keys("13414646629")
    time.sleep(1)
    driverID.clear()
    time.sleep(1)
    driverID.send_keys("13414646629")

    # 处理密码输入
    driverPAS = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//input[@placeholder='请输入密码']"))
    )
    driverPAS.send_keys('ALLEN060805')
    time.sleep(1)
    driverPAS.clear()
    time.sleep(1)
    driverPAS.send_keys('ALLEN060805')

    # 定位并点击登录按钮（关键修复）
    # 1. 修正CSS选择器：用.连接多个class
    # 2. 等待按钮启用（移除disabled状态）
    login_button = wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR,
            "button.el-button.el-button--primary.el-button--large.cp-login-btn"))
    )
    login_button.click()

except Exception as e:
    print(f"错误信息: {e}")
    driver.save_screenshot("error.png")  # 保存错误截图用于调试
