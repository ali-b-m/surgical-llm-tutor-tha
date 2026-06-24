import os, warnings
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores.faiss import FAISS
from openai import OpenAI

# Load OPENAI_API_KEY from a local .env file (see .env.example). Never hard-code keys.
load_dotenv()
assert os.getenv("OPENAI_API_KEY"), \
    "OPENAI_API_KEY is not set. Copy .env.example to .env and add your key."

# Directory holding the FAISS indices, with one sub-folder per retrieval level
# (lvl1 = simulator guidance / Tier 2, lvl2 = THA textbook corpus / Tier 3).
# Build these indices first with Database2VectorBase.py (see README).
VECTORSTORE_ROOT = os.getenv("VECTORSTORE_ROOT", "./VectorDatabase5_short")


def number_to_ordinal_word(number: int):
    ordinal_map = {
        1: "first (Femoral head resection)",
        2: "second (Reaming)",
        3: "third (Cup insertion)",
        4: "fourth (Broaching)",
        5: "fifth (Stem insertion)",
        6: "sixth",
        7: "seventh"
    }
    return ordinal_map.get(number, str(number))

def vectorBaseLLMFunc(currentphase=1, lvl=1, threshold=0.5, question="what are the advanrages of interior approach THA",
                      sceneDiscription="Orientation and position suggestions is not provided", numTopChunks=20):
    # ------------------------------------------------------------------
    INDEX_DIR   = f"{VECTORSTORE_ROOT}/lvl{lvl}"
    warnings.filterwarnings("ignore")
    str_phase = number_to_ordinal_word(currentphase)

    # 1) load vector-store ------------------------------------------------------
    embeddings = OpenAIEmbeddings()
    vectorstore = FAISS.load_local(
        folder_path = INDEX_DIR,
        embeddings  = embeddings,
        index_name  = "index",
        allow_dangerous_deserialization = True   # ← add this line
    )

    # 2) retrieve ---------------------------------------------------------------
    top_docs = vectorstore.similarity_search_with_score(question, k=numTopChunks)
    retrieved_text = "\n---\n".join(
        d.page_content for d, s in top_docs if s < threshold
    ) or "No sufficiently relevant literature was found."

    # 3) prompt GPT-4.1 ---------------------------------------------------------
    prompt = f"""
    You are a surgical AI instructor for a medical training simulator and an intern or a medical student is asking you questions.

    current phase in the simulator is {str_phase} phase.

    ### Scene description of movements and errors of the simulator:
    {sceneDiscription}

    ### Retrieved Literature:
    {retrieved_text}

    ### Question:
    {question}

    Your task: Answer the question only if there is clear supporting information in the retrieved text above.
    Do not use your general knowledge. Keep your answer less than around 100 words and only what is needed.
    If the question was about positions or orientations or error and how to move tools use Scene description information.
    If you want to navigate the user, or want to tell him his error, instead of using numbers lets use words. for example for lower than 2 cm use slightly.

    If you cannot find enough evidence in the retrieved text, respond only with this word: Failed
    """
    client  = OpenAI()
    answer  = client.chat.completions.create(
                model="gpt-4.1",
                # model="gpt-4.1-mini-2025-04-14",
                temperature=0,
                seed=2,
                messages=[{"role": "user", "content": prompt}]
              ).choices[0].message.content

    response_final = "level 1 answer: " + answer
    # print(response_final)

    if answer=="Failed":
        lvl=2
        INDEX_DIR = f"{VECTORSTORE_ROOT}/lvl{lvl}"
        warnings.filterwarnings("ignore")
        str_phase = number_to_ordinal_word(currentphase)

        # 1) load vector-store ------the------------------------------------------------
        embeddings = OpenAIEmbeddings()
        vectorstore = FAISS.load_local(
            folder_path=INDEX_DIR,
            embeddings=embeddings,
            index_name="index",
            allow_dangerous_deserialization=True  # ← add this line
        )
        # 2) retrieve ---------------------------------------------------------------
        top_docs = vectorstore.similarity_search_with_score(question, k=numTopChunks)
        retrieved_text = "\n---\n".join(
            d.page_content for d, s in top_docs if s < threshold
        ) or "No sufficiently relevant literature was found."

        # 3) prompt GPT-4.1 ---------------------------------------------------------
        prompt = f"""
            You are a surgical AI instructor for a medical training simulator and an intern or a medical student is asking you questions.

            current phase in the simulator is {str_phase} phase.

            ### Scene description of movements and errors of the simulator:
            {sceneDiscription}

            ### Retrieved Literature:
            {retrieved_text}

            ### Question:
            {question}

            Your task: Answer the question only if there is clear supporting information in the retrieved text above.
            Do not use your general knowledge if the answer is not present. Keep your answer less than around 100 words.
            Do not provide the source if was not asked. Do not use numbered or bulleted lists in the response.

            If you cannot find enough evidence in the retrieved text, respond only with this word: Failed
            """
        client = OpenAI()
        answer = client.chat.completions.create(
            model="gpt-4.1" ,
            # model="gpt-4.1-mini-2025-04-14" ,
            temperature=0,
            seed=2,
            messages=[{"role": "user", "content": prompt}]
        ).choices[0].message.content
        response_final = "level 2 answer: " + answer
        # print(response_final)
    return response_final

"""xx=vectorBaseLLMFunc(question="what is the most important phase in total hip replacement surgery?")
print(xx)"""
