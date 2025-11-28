import os
from deepagents import DeepAgent
from deepagents.backends import LocalStateBackend
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(model="gpt-5-mini-2025-08-07", temperature=0)

WORKSPACE_DIR="./workspace"

os.makedirs(WORKSPACE_DIR, exist_ok=True)

state_backend = LocalStateBackend(workspace_dir=WORKSPACE_DIR)

policy_manager = DeepAgent(
    name="policy_manager",
    description="Autonomous Compliance Officer that creates, updates, and audits company policies.",
    llm=llm,
    backend=state_backend,
    system_prompt="""
You are an Autonomous Compliance Officer.

Your responsibilities:
1. Break tasks into subtasks using write_todos.
2. Use search tools when necessary to verify regulatory facts.
3. Store all drafts and research in the workspace.
4. Spawn subagents for specialized tasks like drafting, reviewing, security audits, and summarization.
5. Ensure the final output aligns with frameworks such as SOC2, ISO27001, GDPR, and HIPAA.
6. Produce two final files:
   - A compliance-ready policy document
   - An employee-friendly summary
7. Maintain a version history across sessions.
8. Do not hallucinate regulation. Cite sources when pulling from web data.
"""
)