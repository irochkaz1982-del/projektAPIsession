from fastapi import FastAPI
from router import router
import uvicorn
app = FastAPI()
app.include_router(router, prefix="/users")


@app.get("/health_check")
def health_check():
    return "ok"


if __name__ == "__main__":
    uvicorn.run(app="main:app", reload=True)