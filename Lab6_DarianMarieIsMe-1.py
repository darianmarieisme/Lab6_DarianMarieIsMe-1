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

if username in login_credentials:
    if username == 'guest':
        access_string: str = 'guest access.'
    else:
        access_string: str = 'Security Level 1.'
    
    for i in range(3):

        password: str = input('Enter password: ')

        if login_credentials[username] == password:
            print(f"Welcome, {username}. You have {access_string}")
            break
        else:
            print(wrong_password_string)
    else:
        print(system_fail_string)
else:
    print(unknown_string)
