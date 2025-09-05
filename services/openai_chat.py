import os
from openai import OpenAI
from utils.session import get_history
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def streamer_chat(model: str, temperature: float):
    messages = get_history()
    with client.chat.completions.with_streaming_response.create(
        model = model,
        messages= messages,
        temperature=temperature,
        stream=True
    ) as stream:
        for event in stream:
            if event.type == "response.delta" and event.delta.get("content"):
                yield event.delta["content"]