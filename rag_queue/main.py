from .server import app
from dotenv import load_dotenv
import uvicorn

load_dotenv()


def main():
    uvicorn.run(app, host="0.0.0.0", port=8000)


main()

# to run server
# python3 -m rag_queue.main

