from fastapi import FastAPI
from fastapi.responses import PlainTextResponse
from datetime import datetime

app = FastAPI()

@app.get("/hello", response_class=PlainTextResponse)
def say_hello(username: str):
    """
    接收 GET 請求，並從 query parameter 中取得 username。
    回傳格式：Hello <username>, now is <現在日期時間>
    """
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return f"Hello {username}, now is {current_time}"
