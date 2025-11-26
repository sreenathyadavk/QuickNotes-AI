# import logging
# from fastapi import FastAPI, HTTPException
# from fastapi.middleware.cors import CORSMiddleware
# from pydantic import BaseModel
# import requests
# import json
# import re
# import sys

# # Configure Logging
# logging.basicConfig(
#     level=logging.INFO,
#     format="%(asctime)s [%(levelname)s] %(message)s",
#     handlers=[logging.StreamHandler(sys.stdout)]
# )
# logger = logging.getLogger(__name__)

# app = FastAPI()

# # Enable CORS
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# class GenerateRequest(BaseModel):
#     text: str
#     mode: str = "summarize" # 'summarize' or 'question'
#     model: str = "llama3.1:8b"

# OLLAMA_API_URL = "http://localhost:11434/api/generate"

# @app.post("/api/generate")
# async def generate_content(request: GenerateRequest):
#     logger.info(f"Received request: Mode={request.mode}, Model={request.model}, TextLength={len(request.text)}")
    
#     if request.mode == "question":
#         prompt = f"""
#         You are a helpful assistant. Answer the following question concisely and accurately.
        
#         Question:
#         "{request.text}"
        
#         Return the answer as a JSON object with a single key "answer".
#         Example: {{ "answer": "The sky is blue because..." }}
#         IMPORTANT: Return ONLY valid JSON. No markdown formatting.
#         """
#     else:
#         prompt = f"""
#         You are an expert study assistant. Analyze the following text and provide a structured JSON response.
#         The response must be a valid JSON object with the following keys:
#         - "summary": A concise paragraph summarizing the text.
#         - "keyPoints": An array of strings, each being a key takeaway.
#         - "cheatSheet": An object where keys are concepts and values are brief explanations/definitions.
#         - "flashcards": An array of objects, each with "question" and "answer" keys.

#         Text to analyze:
#         "{request.text}"

#         IMPORTANT: Return ONLY valid JSON. No markdown formatting. Do not include ```json or ``` blocks.
#         """

#     payload = {
#         "model": request.model,
#         "prompt": prompt,
#         "stream": False,
#         "format": "json"
#     }

#     try:
#         logger.info("Sending request to Ollama...")
#         response = requests.post(OLLAMA_API_URL, json=payload, timeout=120) # 2 minute timeout for local models
#         response.raise_for_status()
        
#         data = response.json()
#         raw_text = data.get("response", "")
#         logger.info("Ollama response received.")
        
#         # Clean up any potential markdown code blocks
#         cleaned_text = re.sub(r'```json\s*', '', raw_text)
#         cleaned_text = re.sub(r'```\s*', '', cleaned_text).strip()

#         try:
#             parsed_json = json.loads(cleaned_text)
#             logger.info("JSON parsed successfully.")
#             return parsed_json
#         except json.JSONDecodeError as e:
#             logger.error(f"Failed to parse JSON: {cleaned_text}")
#             raise HTTPException(status_code=500, detail=f"Model failed to generate valid JSON. Raw output: {cleaned_text[:100]}...")

#     except requests.exceptions.RequestException as e:
#         logger.error(f"Ollama API Error: {e}")
#         raise HTTPException(status_code=502, detail=f"Failed to connect to Ollama: {str(e)}")
#     except Exception as e:
#         logger.error(f"Server Error: {e}")
#         raise HTTPException(status_code=500, detail=str(e))

# if __name__ == "__main__":
#     import uvicorn
#     logger.info("Starting backend on port 8001...")
#     uvicorn.run(app, host="0.0.0.0", port=8001)
import logging
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import requests
import json
import re
import sys
import textwrap

# Logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[logging.StreamHandler(sys.stdout)]
)
logger = logging.getLogger(__name__)

app = FastAPI()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class GenerateRequest(BaseModel):
    text: str
    mode: str = "summarize"  # 'summarize' or 'question'
    model: str = "llama3.1:8b"

OLLAMA_API_URL = "http://localhost:11434/api/generate"

# Helper: call Ollama
def call_ollama(prompt, model, timeout=120):
    payload = {"model": model, "prompt": prompt, "stream": False, "format": "json"}
    response = requests.post(OLLAMA_API_URL, json=payload, timeout=timeout)
    response.raise_for_status()
    data = response.json()
    raw_text = data.get("response", "")
    # Clean markdown
    cleaned_text = re.sub(r'```json\s*', '', raw_text)
    cleaned_text = re.sub(r'```\s*', '', cleaned_text).strip()
    return cleaned_text

# Helper: parse JSON safely
def parse_json_safe(raw_text):
    try:
        return json.loads(raw_text)
    except json.JSONDecodeError:
        raise HTTPException(status_code=500, detail=f"Failed to parse JSON: {raw_text[:200]}...")

# Helper: split text into chunks
def chunk_text(text, chunk_size=2000):
    return textwrap.wrap(text, chunk_size, break_long_words=False, replace_whitespace=False)

@app.post("/api/generate")
async def generate_content(request: GenerateRequest):
    logger.info(f"Received request: Mode={request.mode}, Model={request.model}, TextLength={len(request.text)}")

    # Escape triple quotes
    safe_text = request.text.replace('"""', '\"\"\"')

    if request.mode == "question":
        prompt = f"""
You are a helpful assistant. Answer the following question concisely and accurately.

Question:
\"\"\"{safe_text}\"\"\"

Return the answer as a JSON object with a single key "answer".
Example: {{ "answer": "The sky is blue because..." }}
IMPORTANT: Return ONLY valid JSON. No markdown formatting.
"""
        cleaned_text = call_ollama(prompt, request.model)
        return parse_json_safe(cleaned_text)

    else:
        # Split long text into chunks
        chunks = chunk_text(safe_text, chunk_size=2000)
        combined_summary = {
            "summary": "",
            "keyPoints": [],
            "cheatSheet": {},
            "flashcards": []
        }

        for i, chunk in enumerate(chunks):
            logger.info(f"Processing chunk {i+1}/{len(chunks)} (length={len(chunk)})")
            prompt = f"""
You are an expert AI study assistant. Analyze the following notes and return a strict JSON response in this exact format:

{{
  "summary": "A concise paragraph summarizing the notes (3-5 sentences).",
  "keyPoints": ["Important points extracted from the text."],
  "cheatSheet": {{"Concept": "Definition or explanation."}},
  "flashcards": [{{"question": "Question from notes", "answer": "Answer"}}]
}}

Rules:
1. Return ONLY valid JSON. Do NOT include markdown, ```json, or any other formatting.
2. Include only information present in the input. Do NOT invent unrelated concepts.
3. If a section is empty, use empty arrays/dictionaries as appropriate.
4. Keep summaries concise but informative.

Notes:
\"\"\"{chunk}\"\"\"
"""
            cleaned_text = call_ollama(prompt, request.model)
            parsed = parse_json_safe(cleaned_text)

            # Combine results
            combined_summary["summary"] += parsed.get("summary", "") + " "
            combined_summary["keyPoints"].extend(parsed.get("keyPoints", []))
            combined_summary["cheatSheet"].update(parsed.get("cheatSheet", {}))
            combined_summary["flashcards"].extend(parsed.get("flashcards", []))

        # Strip extra spaces
        combined_summary["summary"] = combined_summary["summary"].strip()
        return combined_summary

if __name__ == "__main__":
    import uvicorn
    logger.info("Starting backend on port 8001...")
    uvicorn.run(app, host="0.0.0.0", port=8001)
