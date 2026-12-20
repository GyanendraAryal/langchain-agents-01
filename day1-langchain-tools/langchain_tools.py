from langchain_community.tools import DuckDuckGoSearchRun

search_tools = DuckDuckGoSearchRun()
results = search_tools.invoke("nepal cricket latest news")
print(results)
