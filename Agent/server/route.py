from fastapi import FastAPI
app=FastAPI()
@app.get("/")
def demo():
    return "hello from server"
