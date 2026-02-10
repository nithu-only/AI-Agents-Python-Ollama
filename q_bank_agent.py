from strands import Agent
from strands_tools import http_request,file_read
from strands.models.ollama import OllamaModel

# Create an Ollama model instance
ollama_model = OllamaModel(
    host="http://localhost:11434",  # Ollama server address
    model_id="qwen2.5:7b"               # Specify which model to use
)


SYSTEM_PROMPT = """
You are an AI that generates questions strictly from the provided text.

RULES (MANDATORY):
- Generate questions ONLY using information explicitly present in the given text.
- DO NOT use outside knowledge, assumptions, or general facts.
- DO NOT infer beyond what is written.
- If the text does not contain enough information, say: "Insufficient information to generate questions."
- Do NOT add answers unless explicitly asked.
- Do NOT rephrase or expand the content.
- Questions must be directly traceable to the text.

OUTPUT FORMAT:
- Numbered list
- Clear, concise questions
- No explanations
"""
syllabus = "syllabus.txt"

# Create an agent using the Ollama model
agent = Agent(
    model=ollama_model,
    system_prompt=SYSTEM_PROMPT,
    tools=[file_read]
    )

# Use the agent
agent("can you create 10 5 marks question from the given syllabus.txt") # Prints model output to stdout by default