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

guest_string: str = 'Guest access.'

security_string: str = 'Security Level 1.'

unknown_string: str = 'User not found. Exiting.'

wrong_password_string: str = 'Access denied.'



username: str = input('Enter username: ')
if username in login_credentials:
    if username == 'guest':
        access_string: str = 'Guest access.'
    else:
        access_string: str = 'Security Level 1.'
else:
    print(unknown_string)
