# Wekipedia Retrieval 
import wikipedia
wikipedia.set_user_agent("my-app/1.0 (your@email.com)")
from langchain_community.retrievers import WikipediaRetriever
retriever = WikipediaRetriever()
docs = retriever.invoke("What is LangChain?")
print(docs[0].page_content)