import json
import os
from typing import Annotated

import requests
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage
from langchain_core.tools import InjectedToolArg, tool
# from langchain_openai import ChatOpenAI
from langchain_groq import ChatGroq

load_dotenv()
# model = ChatOpenAI(model="gpt-6-luna")
model = ChatGroq(model="openai/gpt-oss-120b")


@tool
def conversion_factor(base_currency: str, target_currency: str) -> dict:
    """This function fetches the currency conversion factor between the given basecurrency and a target currency"""
    url = (
        f"https://api.fastforex.io/fetch-one?from={base_currency}&to={target_currency}"
    )
    headers = {
        "X-API-Key": os.getenv("FASTFOREX_API_KEY"),
        "Accept": "application/json",
    }
    response = requests.get(url, headers=headers)
    return response.json()


@tool
def convert(
    base_currency_value: int, conversion_rate: Annotated[float, InjectedToolArg]
) -> float:
    """Given a currency conversion rate this function calculates the target currency value from a given base currency value"""
    return base_currency_value * conversion_rate


llm_with_tools = model.bind_tools([conversion_factor, convert])
messages = [
    HumanMessage(
        "what is the conversion factor between NPR and USD and based on that can you convert 1000NPR to USD"
    )
]

conversion_rate = None

# Loop handles Turn 1 (conversion_factor), Turn 2 (convert with injected rate), and Turn 3 (final answer)
while True:
    ai_message = llm_with_tools.invoke(messages)
    messages.append(ai_message)

    if not ai_message.tool_calls:
        break

    for tool_call in ai_message.tool_calls:
        if tool_call["name"] == "conversion_factor":
            tool_message1 = conversion_factor.invoke(tool_call)
            messages.append(tool_message1)

            # Extract the rate dynamically using the target_currency argument
            target = tool_call["args"]["target_currency"].upper()
            conversion_rate = json.loads(tool_message1.content)["result"][target]
            print(f"Extracted rate: {conversion_rate}")

        elif tool_call["name"] == "convert":
            # Inject the hidden InjectedToolArg before invoking convert
            tool_call["args"]["conversion_rate"] = conversion_rate
            tool_message2 = convert.invoke(tool_call)
            messages.append(tool_message2)

print(ai_message.text)
