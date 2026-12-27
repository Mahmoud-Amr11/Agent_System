from dotenv import load_dotenv
from langchain.chat_models import init_chat_model


load_dotenv()

model=init_chat_model(
    "google_genai:gemini-3.5-flash-lite",
    temperature=0.2
)


# response=model.invoke("what is the capital of egypt?")
# print(response.content[0]['text'])