from langchain_core.tools import tool


@tool
def multiply(a: int, b: int) -> int:
    "Multiplication of two numbers"
    return a * b


@tool
def add(a: int, b: int) -> int:
    "Addition of two numbers"
    return a + b


class MathToolKit:
    def get_tools(self):
        return [multiply, add]


toolkit = MathToolKit()
tools = toolkit.get_tools()


# print(tools)
for tool in tools:
    print(tool.name)
