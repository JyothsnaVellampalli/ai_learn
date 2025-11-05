from pickle import FALSE
from dotenv import load_dotenv
from typing import Optional
from typing_extensions import TypedDict, Literal
from openai import OpenAI
from langgraph.graph import StateGraph, START, END


load_dotenv()

openai_client = OpenAI()


class State(TypedDict):
    user_query: str
    llm_response: Optional[str]
    isGood: bool
    

graph_builder = StateGraph(State)


def chatbot(state: State):
    response =  openai_client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "user", "content": state.get("user_query")}
        ]
    )
    state["llm_response"] = response.choices[0].message.content
    return state


def chatbot_gemini(state: State):
    response =  openai_client.chat.completions.create(
        model="gpt-5",
        messages=[
            {"role": "user", "content": state.get("user_query")}
        ]
    )
    state["llm_response"] = response.choices[0].message.content
    return state


# Conditional check
def evaluate_reponse(state: State) -> Literal["chatbot_gemini", "end_node"]:
    # Add a llm call to validate response
    if False:
        return "end_node"
    else:
        return "chatbot_gemini"


def end_node(state: State):
    return state


graph_builder.add_node("chatbot", chatbot)
graph_builder.add_node("chatbot_gemini", chatbot_gemini)
graph_builder.add_node("end_node", end_node)


graph_builder.add_edge(START, "chatbot")
graph_builder.add_conditional_edges("chatbot", evaluate_reponse)

graph_builder.add_edge("chatbot_gemini", "end_node")
graph_builder.add_edge("end_node", END)

graph = graph_builder.compile()

updated_state = graph.invoke(State({"user_query": "Hi! I am Jyothsna, what is 2 + 2"}))

print(updated_state, "updated_state")

