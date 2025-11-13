from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient

def build_coding_agent(api_key: str) -> AssistantAgent:
    model = OpenAIChatCompletionClient(api_key=api_key)
    system_prompt = (
        "You are a software developer. You will be given a JSON object with the "
        "current application state and a task with acceptance criteria. Modify "
        "the repository and return a git diff that implements the change. "
        "Explain any design decisions you make."
    )
    return AssistantAgent(model=model, system_prompt=system_prompt)

