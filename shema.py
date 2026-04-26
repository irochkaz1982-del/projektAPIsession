from pydantic import BaseModel, Field, constr



class Userscreated(BaseModel): 
    name: constr(min_length = 2, strip_whitespace=True)
    age: int
    password: constr()

class Userscreated_R(BaseModel):
    name: str
    age: int

class Autoriz_A(BaseModel):
    name: str
    password: str

class Change_Age(BaseModel):
     age: int

class Change_Password(BaseModel):
    password: str