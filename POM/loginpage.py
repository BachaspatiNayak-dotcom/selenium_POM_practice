
class LoginPage:

    url="https://demowebshop.tricentis.com/login "

    def __init__(self,driver):
        self.driver=driver

    def open(self):
        self.driver.get(self.url)

    def email_tf(self,un):
        self.driver.find_element("id","Email").send_keys(un)

    def password_tf(self,pw):
        self.driver.find_element("id","Password").send_keys(pw)

    def login_btn(self):
        self.driver.find_element("xpath","//input[@value='Log in']").click()