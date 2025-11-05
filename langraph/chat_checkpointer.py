from dotenv import load_dotenv
from typing import Annotated
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.checkpoint.mongodb import MongoDBSaver
from langchain.chat_models import init_chat_model

load_dotenv()


class State(TypedDict):
    messages: Annotated[list, add_messages]

graph_builder = StateGraph(State)

llm = init_chat_model(model="gpt-5", model_provider="openai")


def chatbot(state: State):
    resp = llm.invoke(state.get("messages"))
    return {"messages": [resp]}


graph_builder.add_node("chatbot", chatbot)

graph_builder.add_edge(START, "chatbot")
graph_builder.add_edge("chatbot", END)

DB_URI = "mongodb://admin:password@localhost:27017"
with MongoDBSaver.from_conn_string(DB_URI) as checkpointer:
    graph = graph_builder.compile(checkpointer=checkpointer)
    
    config = {
        "configurable": {
            "thread_id": "1"
        }
    }

    for chunk in graph.stream(
        State({"messages": ["How are u?"]}),
        config,
        stream_mode="values"
    ):
        chunk["messages"][-1].pretty_print()

