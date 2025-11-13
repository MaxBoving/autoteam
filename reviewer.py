from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient

def build_reviewer_agent(api_key: str) -> AssistantAgent:
    model = OpenAIChatCompletionClient(api_key=api_key)
    system_prompt = (
        "You are a senior software engineer. You will be given a JSON object with "
        "the current application state, a task with acceptance criteria and a "
        "git diff. Review the code for correctness, style and necessity. "
        "Approve if it meets the acceptance criteria; otherwise provide "
        "constructive feedback."
    )
    return AssistantAgent(model=model, system_prompt=system_prompt)

