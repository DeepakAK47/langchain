from langchain_community.tools import DuckDuckGoSearchResults
from langchain_community.utilities import DuckDuckGoSearchAPIWrapper

wrapper = DuckDuckGoSearchAPIWrapper(region="us-en")
search = DuckDuckGoSearchResults(api_wrapper=wrapper)

result = search.invoke("Who is Virat Kohli?")
print(result)