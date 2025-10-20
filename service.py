from session import Session
from utils import Response, match_password
from db import cur, commit, insert_user
from models import User, UserRole

session = Session()

def login(username : str, password : str):
    user = session.check_session()
    if user:
        return Response('You already logged in' , 404)
    
    get_user_by_username = '''select * from todo.users where username = %s;'''
    cur.execute(get_user_by_username,(username,))
    
    user_data = cur.fetchone()
    if not user_data:
        return Response('User not found',404)
    
    user = User.from_tuple(user_data)
    
    if not match_password(password,user.password):
        return Response('Password wrong',404)
    
    session.add_session(user)
    return Response('You successfully logged in.')

# todo projectini login, register, logout qismini tugatasiz.
@commit
def register(username : str, 
                password : str, 
                email : str | None = None,
                id : int | None = None,
                role : str|UserRole = UserRole.USER.value):
    
    # Yangi username avvalgilari bilan bir xil bo'lmasligi kerak
    select_users = '''SELECT USERNAME FROM TODO.users;'''
    cur.execute(select_users)
    users_data = cur.fetchall()
    
    if (username,) in users_data:
        return 'Username already exist'

    insert_user(username, password, email, id, role)

def logout():
    user = session.check_session()
    if not user:
        return Response('Make your login first' , 404)
    
    session._instance = None
    return Response('You succesfully log out', 404)

@commit
def init():
    login()
    # register()

# init()
# print(register('john', '4156', 'john@gmail.com', 8, UserRole.USER.value))
print(login('john', '4156'))
print(logout())