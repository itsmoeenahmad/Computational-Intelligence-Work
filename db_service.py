import os
from dotenv import load_dotenv
from pydantic import BaseModel
from datetime import datetime
from pymongo import MongoClient,ASCENDING
from pymongo.server_api import ServerApi
from langchain_core.messages import HumanMessage, AIMessage

load_dotenv()

uri = os.getenv('MONGODB_URL')
client = MongoClient(uri, server_api=ServerApi('1'))

# Checking the mongobAtlas Connection
# try:
#     client.admin.command('ping')
#     print("Success: Pinged your deployment. You successfully connected to MongoDB!")
# except Exception as e:
#     print(f'Error: {e}')

class ChatMessage(BaseModel):
    user_id : str
    human: str
    assistant:str
    timestamp: datetime
    
def save(data : ChatMessage):
    db = client["DB_DS"]["chats"]
    db.insert_one(data.model_dump())

def retrive(user_id:str):
    db = client["DB_DS"]["chats"]
    data = list(db.find(
        {"user_id": user_id}
    ).sort("timestamp",ASCENDING).limit(20))

    messages = []
    for item in data:
        messages.append(HumanMessage(item["human"]))
        messages.append(AIMessage(item["assistant"]))
   
    return messages