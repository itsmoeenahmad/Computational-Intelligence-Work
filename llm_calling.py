import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage
from vector_db_handler import Vector_DB_Handler
from db_service import *

load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

def call_llm(user_id: str, user_query: str):
    vector_db_instance = Vector_DB_Handler()
    reference_data = vector_db_instance.search_vectorDB(
        question=user_query
    )

    chat_history = retrive(user_id=user_id)
    llm = ChatOpenAI(
        model="gemini-2.5-flash",
        temperature=0.2,
        openai_api_key=GEMINI_API_KEY,
        openai_api_base="https://generativelanguage.googleapis.com/v1beta/openai/"
    )
    messages = [
    SystemMessage(
        content=(
        """
            You are a concise, helpful assistant.
            Use the provided reference data to answer the user's question clearly and simply.
            If the reference data is insufficient, respond with: 
            'Sorry, the provided reference data did not contain enough information to answer your question.'
        """
    ))]
    messages.extend(chat_history)
    messages.append(
    HumanMessage(
        content=(
           f"User Question: {user_query}\n\n"
           f"Reference Data: {reference_data}"
        )
    ))
     
    aiResponse = llm.invoke(messages).content

    save(
    ChatMessage(
        user_id=user_id,
        human=user_query,
        assistant=aiResponse,
        timestamp=datetime.now()
        )
    )
    return aiResponse 
