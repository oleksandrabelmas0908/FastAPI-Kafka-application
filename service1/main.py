from fastapi import FastAPI
import uvicorn
import requests

from brocker.producer import produce
from brocker.consumer import get_messages


app = FastAPI()


@app.get("/")
def first_service_root():
    return {"message": "Hello from Service 1"}


@app.post("/produce")
def produce_message(
    message: str,
):
    produce(message, "messages_from_1_to_2")

    status = requests.get("http://service2:8000/process")

    changed_messages = get_messages("messages_from_2_to_1", "service1_group")
    return {"messages": changed_messages, "service2_status": status.json()}


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)