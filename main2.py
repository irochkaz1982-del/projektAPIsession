import uvicorn
from fastapi import FastAPI, HTTPException, Response,Request
from database import db,dbpass
from shema import*
from functools import wraps
app = FastAPI()



def check_auto(fn):
    @wraps(fn)
    def wrapper(request: Request, *args, **kwargs):
        try:
            if request.cookies["auto"] == "False":
                return False    
        except:
             raise HTTPException(status_code=404, detail="user not found")
        
        result = fn(request, *args, **kwargs)
        return result
    return wrapper

@app.post("/users", response_model=Userscreated_R)
def users(user: Userscreated):
    if  user.password in dbpass:
        raise HTTPException(status_code=400, detail="пароль не надежный")
    db[user.name] = {}
    db[user.name]["age"] = user.age
    db[user.name]["password"] = user.password
    return {'name': user.name, 'age': 2023 - user.age, 'password':user.password}

@app.post("/auto")
def auto(user: Autoriz_A, response: Response):
    if not db.get(user.name):
        return False
    if db[user.name]["password"] == user.password:
        response.set_cookie("auto", user.name)
        return True
    return False


@app.get("/exite")
def exite(response: Response):
    response.set_cookie("auto","False")
    

@app.get("/su")
@check_auto
def su(request: Request):
    return db
  
@app.patch("/change_age")
def change(user:Change_Age, request: Request):
    if request.cookies["auto"] != "False":
        name = request.cookies["auto"]
        db[name]["age"] = user.age
        return db[name]
    return False

  
@app.patch("/change_password")
def change(user:Change_Password, request: Request):
    if request.cookies["auto"] != "False":
        name = request.cookies["auto"]
        db[name]["password"] = user.password
        return db[name]
    return False


















if __name__ == "__main__":
    uvicorn.run(app="main2:app", reload=True)