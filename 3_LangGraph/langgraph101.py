from typing import List, Dict
from langgraph.graph import StateGraph, START, END
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

class State (Dict):
    messages: List [Dict [str, str] ]

graph_builder = StateGraph(State)

llm = ChatOpenAI(model_name="gpt-4o-mini", temperature=0)

def chatbot(state: State):
    response = llm.invoke(state['messages'])
    # Extract the content string from the response object
    content = response.content if hasattr(response, 'content') else str(response)
    state['messages'].append({"role": "assistant", "content": content})
    return {"messages": state['messages']}

#Add graph and edges
graph_builder.add_node("chatbot", chatbot)
graph_builder.add_edge(START, "chatbot")
graph_builder.add_edge("chatbot", END)

# Compile the graph
graph = graph_builder.compile()

# Stream updates
def stream_graph_updates(user_input: str):
    state = {"messages": [{"role": "user", "content": user_input}]}
    for event in graph.stream(state):
        for value in event.values():
            # Extract just the content string from the last message
            last_message = value['messages'][-1]
            print("Assistant:", last_message['content'])

# Run chatbot in a loop
if __name__ == "__main__":
    print("Welcome to Langgraph101 Chatbot! Type 'exit' to quit.")
    while True:
        try:
            user_input = input("You: ")
            if user_input.lower() in ['exit', "quit", "stop", "q"]:
                print("Goodbye!")
                break

            stream_graph_updates(user_input)
        
        except Exception as e:
            print(f"An error occurred: {e}")
            break