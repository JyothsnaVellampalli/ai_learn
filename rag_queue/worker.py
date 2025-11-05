from dotenv import load_dotenv
from openai import OpenAI
from langchain_openai import OpenAIEmbeddings
from langchain_qdrant import QdrantVectorStore

load_dotenv()

openai_client = OpenAI()


embedding_model = OpenAIEmbeddings(
    model="text-embedding-3-large",
)

vector_store = QdrantVectorStore.from_existing_collection(
    embedding=embedding_model,
    url="http://localhost:6333",
    collection_name="test_collection"
)


def process_query(user_input: str):
    search_results = vector_store.similarity_search(user_input)

    context = "".join([
        f"Page Content: {result.page_content}\n PageNumber: {result.metadata['page_label']}\nFileLocation: {result.metadata['source']}\n"
        for result in search_results
    ])

    SYSTEM_PROMPT = f"""
        You are a helpful assistant who can answer user query based on available
        context retrieved from a pdf file along with page content and page number.

        You should only answer the user based on the following context, and
        navigate the user to the page number if required.

        Context:
        {context}
    """

    response =  openai_client.chat.completions.create(
        model="gpt-5",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_input}
        ]
    )

    print(f"Response: {response.choices[0].message.content}")
    return response.choices[0].message.content

# To start orker, add this command before for mac
# export OBJC_DISABLE_INITIALIZE_FORK_SAFETY=YES
