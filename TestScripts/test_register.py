from POM.registerpage import RegisterPage

def test_TC1(setup):
    driver=setup

    register=RegisterPage(driver) #creating an object of RegisterPage class
                                  # so we can use it's methods
    register.open()

    register.gender_btn()
    register.firstName_tf("Sachin")
    register.lastName_tf("Nayak")
    register.email_tf("sachinnayak@gmail.com")
    register.password_tf("12345")
    register.confirm_password_tf("12345")
    register.register_btn()