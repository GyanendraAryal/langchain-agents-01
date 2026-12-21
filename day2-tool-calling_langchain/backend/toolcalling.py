import requests
from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage
from dotenv import load_dotenv

load_dotenv()
model = ChatOpenAI(model="gpt-6-luna")


@tool
def multiply(a: int, b: int) -> int:
    """ "Given two numbers a and b this tool returns their product"""
    return a * b


model_with_tool = model.bind_tools([multiply])
# result = model_with_tool.invoke(HumanMessage("What is 4 multiplied by 5?"))

query = HumanMessage("Can you multiply 3 with 7?")
messages = [query]
result = model_with_tool.invoke(messages)
messages.append(result)
tool_result = multiply.invoke(result.tool_calls[0])
messages.append(tool_result)
# print(messages)

final = model_with_tool.invoke(messages).content
print(final)


# print(result.tool_calls[0]["args"])
# print(result.tool_calls[0])
# response = multiply.invoke(result.tool_calls[0]['args'])
# response = multiply.invoke(result.tool_calls[0])
# print(response)
