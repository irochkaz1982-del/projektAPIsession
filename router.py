from service import newusers, newauto, newage, newpass
from shema import*
from fastapi import APIRouter,Response,Request, HTTPException, Depends
router = APIRouter()
# from database import db
from DB import SessionLocal
from functools import wraps
from sqlalchemy.orm import Session


def getdb():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def check_auto(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        request = kwargs['request']
        if request.cookies.get("session") is None:  # поменять auto
            raise HTTPException(status_code = 404, detail = "user not autorize")
    
        result = fn(*args, **kwargs)
        return result
    return wrapper






@router.post("/users", response_model=Userscreated_R) # Скажи FastAPI: "Если придёт POST-запрос на /users, вызови  функцию ниже".
def users(user: Userscreated, db: Session = Depends(getdb)):
    result = newusers(user, db)
    return result


@router.post("/auto")
def auto(user: Autoriz_A, response: Response, db: Session = Depends(getdb)):
    result = newauto(response, user,db)
    return result


@router.get("/exite")
def exite(response: Response):
    response.delete_cookie("auto")
    


@router.patch("/change_age")
@check_auto
def change(user:Change_Age, request: Request, db: Session = Depends(getdb)):
    result = newage(request, user, db)
    return result


@router.patch("/change_password")
@check_auto
def change(user:Change_Password, request: Request, db: Session = Depends(getdb)):
    result = newpass(request, user,db)
    return result




