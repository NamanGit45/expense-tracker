from fastapi import APIRouter

router = APIRouter(prefix="/demo", tags=["demo"])


@router.get("/hello/{name}")
def say_hello(name: str, shout: bool = False):
    message = f"Hello, {name}!"
    return {"message": message.upper() if shout else message}


@router.post("/echo")
def echo(payload: dict):
    return {"you_sent": payload}


counter = {"value": 0}


@router.post("/counter/increment")
def increment():
    counter["value"] += 1
    return counter


@router.put("/counter")
def set_counter(payload: dict):
    counter["value"] = payload["value"]
    return counter
