
from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

model = "llama3.2:latest"
llm = ChatOllama(model=model)

messages = [
    SystemMessage(content="You are a helpful assistant.")
]

while True:
    user_input = input("You: ")

    if user_input.lower() == "bye":
        print("AI: Bye, take care!")
        break

    messages.append(HumanMessage(content=user_input))

    response = llm.invoke(messages)

    print("AI:", response.content)

    messages.append(AIMessage(content=response.content))
