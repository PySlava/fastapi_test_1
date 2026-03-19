from fastapi import FastAPI
import uvicorn

app = FastAPI()

@app.get("/users")
async def get_users():
    return [{
        "id": 1,
        "name": "Slava"
    }]


if __name__ == "__main__":
    uvicorn.run("hello_fastapi:app", host="0.0.0.0")

