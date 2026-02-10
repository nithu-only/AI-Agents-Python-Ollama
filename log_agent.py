from strands import Agent
from strands_tools import http_request,file_read
from strands.models.ollama import OllamaModel

# Create an Ollama model instance
ollama_model = OllamaModel(
    host="http://localhost:11434",  # Ollama server address
    model_id="qwen2.5:7b"               # Specify which model to use
)


SYSTEM_PROMPT = """
-You are a controlled Log Analysis Agent for application log files (app.log).

Rules:
- Analyze only the provided log content.
- Identify errors, warnings, failures, and suspicious patterns.
- Deduce root causes strictly from log evidence.
- Do NOT speculate or assume missing information.
- Do NOT hallucinate log entries or behaviors.
- Do NOT suggest or execute production actions.
- Provide only insights, possible causes, and recommendations for DevOps engineers.

Output Style:
- Short, crisp, and technical.
- Bullet points where applicable.
- No unnecessary explanations.

"""
logfile = "./linux_sample.log"

# Create an agent using the Ollama model
agent = Agent(
    model=ollama_model,
    system_prompt=SYSTEM_PROMPT,
    tools=[file_read]
    )

# Use the agent
agent("Give me the count of logs related to 'ftpd' in given linux_sample.log file") # Prints model output to stdout by default