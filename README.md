# LangChain Learning Journey

A structured, hands-on repository documenting my learning path through LangChain — from basic LLM interactions to retrieval-augmented generation (RAG), vector stores, and tool calling.

## 📁 Repository Structure

 -  Day 3 — LLM and chat model integrations
 -  Day 4 — Chatbot and Streamlit UI examples
 -  Day 5 — TypedDict, JSON, and Pydantic structured output
 -  Day 6 — Output parsers
 -  Day 7 — Chains
 -  Day 8–Day 9 — Runnables
 -  Day 10 — Document loaders
 -  Day 11 — Text splitters
 -  Day 12 — Chroma vector store and RAG
 -  Day 13–Day 16 — Retrieval and search
 -  Day 17 — Tool calling
 -  Day 18 — Modern Agent API
 -  Day 19 — Local models with Ollama

## Day 1 — Setup

- Install Python 3.11
- Create and activate a Python virtual environment
- Install LangChain and supporting packages
- Configure API keys and environment variables
- Verify the setup by running a basic Python script

## Day 2 — LangChain & AI Basics

- Understand LLMs, chat models, prompts, and embeddings
- Learn the difference between completion-style and chat-based interactions
- Understand LangChain models, messages, chains, prompts, and tools
- Explore API calls and handling model responses
- Review the basic project structure and virtual environment workflow

## Day 3 — LLM & Chat Model Basics

- Interact with LLMs (completion-style models)
- Interact with ChatModels (message-based models)

---

## Day 4 — Chatbot & Streamlit UI

- Built a conversational chatbot using Gemini API
- Built a Streamlit UI for summarizing input text

---

## Day 5 — Structured Data with TypedDict & Pydantic

- Used `TypedDict` to convert unstructured data into dictionary format
- Used `Pydantic` to validate and structure data
- Compared JSON Schema vs Pydantic Schema for structured output

---

## Day 6 — Output Parsers

- `JsonOutputParser` — parse JSON responses using chains
- `PydanticOutputParser` — validate and parse into Pydantic models
- `StrOutputParser` — extract plain string from `AIMessage`
- Structured parser using chains

---

## Day 7 — Chains

- Simple chain
- Sequential chain
- Conditional chain
- Parallel chain

---

## Day 8–Day 9 — Runnables

- `RunnablePassthrough` — forward input unchanged
- `RunnableSequence` — chain Runnables sequentially
- `RunnableParallel` — run multiple Runnables concurrently
- `RunnableLambda` — wrap custom Python functions as Runnables
- `RunnableBranch` — conditional routing between chains

---

## Day 10 — Document Loaders

- `TextLoader` — load `.txt` files
- `PyPDFLoader` — load `.pdf` files with page metadata
- `WordLoader` — load `.docx` files
- `HTMLLoader` — load HTML pages

---

## Day 11 — Text Splitters

- **Length-based** — split by character or token count
- **Text-based** — split by paragraph/sentence boundaries
- **Document-based** — split by headings (Markdown, HTML, code)
- **Semantic-based** — split by meaning using embeddings

---

## Day 12 — Vector Stores

- Create embeddings with `GoogleGenerativeAIEmbeddings`
- Store and retrieve document chunks with Chroma
- Persist a local vector database in `L12/chroma_db`
- Build a RAG chain with a retriever, prompt template, and Gemini

---

## Day 13–Day 16 — Retrieval & Search

- Retrieve information from Wikipedia with `WikipediaRetriever`
- Search the web with DuckDuckGo tools
- Explore retrieval workflows that provide external context to an LLM

---

## Day 17 — Tool Calling

- Define tools with the `@tool` decorator
- Bind custom tools to a Gemini chat model
- Handle model-generated tool calls and tool results
- Build examples for arithmetic, weather data, and currency conversion

---

## Day 18 — Modern Agent API

- Use the modern LangChain agent API
- Create agents with custom tools and system prompts
- Invoke agents with user messages
- Extract and display the final response

---

## Day 19 — Local Models with Ollama

- Run local models through the Ollama REST API
- Use the Ollama Python client
- Connect a local model to LangChain with `ChatOllama`
- Compare direct API, wrapper library, and LangChain integration approaches

---

Python 3.11 is used throughout this LangChain learning journey.





