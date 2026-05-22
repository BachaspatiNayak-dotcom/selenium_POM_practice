





class RegisterPage:

    url = "https://demowebshop.tricentis.com/register"

    def __init__(self,driver):
        self.driver=driver

    def open(self):
        self.driver.get(self.url)

    def gender_btn(self):
        self.driver.find_element("id","gender-male").click()

    def firstName_tf(self,fn):
        self.driver.find_element("id","FirstName").send_keys(fn)

    def lastName_tf(self,ln):
        self.driver.find_element("id","LastName").send_keys(ln)

    def email_tf(self,e):
        self.driver.find_element("id","Email").send_keys(e)

    def password_tf(self,pwd):
        self.driver.find_element("id", "Password").send_keys(pwd)

    def confirm_password_tf(self,cpwd):
        self.driver.find_element("id", "ConfirmPassword").send_keys(cpwd)

    def register_btn(self):
        self.driver.find_element("id","register-button").click()
