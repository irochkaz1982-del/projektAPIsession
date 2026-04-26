
from fastapi import  HTTPException, Response,Request
from shema import*
from DB import User, Session
import uuid

def newusers(user, db):
    newus = User(name =user.name, age = user.age, password = user.password )
    db.add(newus)
    db.commit()
    db.refresh(newus)
    return {'name': user.name, 'age': 2023 - user.age, 'password':user.password}


def newauto(response,user,db):
    userok = db.query(User).filter(User.name==user.name).first()
    if not userok:
        return False
    if userok.verify_password(user.password):
        session_token = str(uuid.uuid4())
        new_session = Session(session_token=session_token, user_id=userok.id)
        db.add(new_session)
        db.commit()
        db.refresh(new_session)
        response.set_cookie("session", session_token)
        return True
    return False


def newage(request, user,db):
    session_token = request.cookies["session"] 
    session = db.query(Session).filter(Session.session_token == session_token).first()
    userage = db.query(User).filter(User.id == session.user_id).first()
    userage.age = user.age
    db.commit()
    db.refresh(userage)
    return userage
  

def newpass(request, user, db):
    session_token = request.cookies["session"]  
    session = db.query(Session).filter(Session.session_token == session_token).first()
    userpass = db.query(User).filter(User.id == session.user_id).first()
    userpass.password = user.password
    db.commit()
    db.refresh(userpass)
    return userpass