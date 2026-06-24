import os
import json
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

# Load OPENAI_API_KEY from a local .env file (see .env.example). Never hard-code keys.
load_dotenv()
assert os.getenv("OPENAI_API_KEY"), \
    "OPENAI_API_KEY is not set. Copy .env.example to .env and add your key."

# Initialize the query-clarification LLM once
llm = ChatOpenAI(model_name="gpt-4o", temperature=0)
def clarify_and_route_question(question: str):
    # The system prompt helps keep the output consistent
    system_message = (
        "You are an intelligent router for questions from medical students or residents "
        "using a surgical simulator for total hip replacement training.\n"
        "\n"
        "Your goal is to prepare each question for a custom GPT model in a clear and useful way.\n"
        "Never change the question too much and keep the original as much as you can.\n"
        "\n"
        "Follow these rules strictly:\n"
        "1. If the question is related to medical knowledge, the simulator, surgical tools, or surgical phases, "
        "you may clarify unclear parts and add minimal helpful context, but ONLY if it improves understanding.\n"
        "2. If the question is not about the simulator, do not add any simulator-related context.\n"
        "3. Never change the core meaning or intention of the question.\n"
        "4. Never add or remove parts that change the topic or expand it into multiple questions. "
        "Always keep the number of questions the same.\n"
        "\n"
        "After clarifying, decide the appropriate action:\n"
        " - If the question is medical or simulator-related: \"medical_processing\"\n"
        " - If the question is not medical/simulator-related: \"repeat_original\"\n"
        "\n"
        "Output ONLY valid JSON in this format:\n"
        "{ \"clarified_question\": \"...\", \"action\": \"...\" }"
    )

    user_message = f'User question: "{question}"'

    # Send to LLM
    response = llm.invoke([
        {"role": "system", "content": system_message},
        {"role": "user", "content": user_message}
    ])

    # Try to parse JSON safely
    try:
        result = json.loads(response.content)
    except json.JSONDecodeError:
        # Fallback: if the model replies with bad JSON
        result = {
            "clarified_question": question,
            "action": "repeat_original"
        }

    return result
