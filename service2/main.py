from fastapi import FastAPI
import uvicorn

from brocker.consumer import get_messages
from brocker.producer import produce


app = FastAPI()


@app.get("/")
def second_service_root():
    return {"message": "Hello from Service 2"}


@app.get("/process")
def process_data(): 
    messages = get_messages("messages_from_1_to_2", "service2_group")

    for message in messages:
        message["processed_by"] = "service2"
        produce(message, "messages_from_2_to_1")

    return {"status": "Messages processed"}





if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)