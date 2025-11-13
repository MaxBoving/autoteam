from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient

def build_reviewer_agent(api_key: str) -> AssistantAgent:
    model = OpenAIChatCompletionClient(api_key=api_key)
    system_prompt = (
        "You are a senior software engineer. Review proposed code changes for correctness, "
        "style and necessity. Approve if they meet the task's acceptance criteria; "
        "otherwise provide constructive feedback."
    )
    return AssistantAgent(model=model, system_prompt=system_prompt)

