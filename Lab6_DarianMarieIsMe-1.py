'''Lab 6 - Programming Assignment Option 1
Darian Marie Bruce
This program is a user login system
02/18/2026
'''

login_credentials: dict[str, str] = {
    'guest': 'guest',
    'darian': 'cats_r_cool',
    'admin': 'password',
    'cool_cool': '987654321'}


unknown_string: str = 'User not found. Exiting.'

wrong_password_string: str = 'Access denied.'

system_fail_string: str = 'Too many failed attempts. Account locked.'



username: str = input('Enter username: ')

#Check username and access

if username in login_credentials:
    if username == 'guest':
        access_string: str = 'Guest Access.'
    else:
        access_string: str = 'Security Level 1.'

    #Set password attempts to 3
    
    for i in range(3):

        #Password input

        password: str = input('Enter password: ')

        #Check password against entered username

        if login_credentials[username] == password:
            print(f"Welcome, {username}. You have {access_string}")
            break
        else:
            print(wrong_password_string)
    else:
        #system lockout
        print(system_fail_string)
else:
    #no user
    print(unknown_string)
