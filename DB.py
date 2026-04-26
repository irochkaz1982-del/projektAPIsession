from sqlalchemy import create_engine , String, Integer, Column
from sqlalchemy.orm import DeclarativeBase, sessionmaker
import bcrypt

def hash_pass(password):
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(password.encode(), salt).decode()



class Base(DeclarativeBase):
    pass

class User(Base):
    __tablename__ = "User"

    id = Column(Integer, primary_key=True, nullable=False)
    name = Column(String, nullable=True)
    age = Column(Integer, nullable=True)
    _password_hash = Column(String, nullable=False)

    @property
    def password(self):
        return self._password_hash
    

    @password.setter
    def password(self, password_nh):
        if not password_nh:
            raise ValueError("password not")
        self._password_hash = hash_pass(password_nh)

    def verify_password(self, password_nh):
        return bcrypt.checkpw(password_nh.encode(), self._password_hash.encode())
 

class Session(Base):
    __tablename__ = "Session"

    session_token = Column(String, primary_key=True, nullable=False)
    user_id = Column(Integer, nullable=False)







engine = create_engine("sqlite:///app.db", echo=True)
SessionLocal = sessionmaker(bind=engine)
Base.metadata.create_all(engine)



