

from POM.loginpage import LoginPage


def test_TC1(setup):
    driver=setup

    login=LoginPage(driver) #creating an object of Loginpage class so we can use it's methods

    login.open()  #entering login page  in browser

    login.email_tf("Sudheer@gmail.com")  #using methods of LoginPage class
    login.password_tf("Sachin")
    login.login_btn()

