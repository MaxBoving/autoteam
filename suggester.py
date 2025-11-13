from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient

def build_suggestion_agent(api_key: str) -> AssistantAgent:
    model = OpenAIChatCompletionClient(api_key=api_key)
    system_prompt = (
        "You are a product strategist. Examine the current application state "
        "and propose the next most valuable features or improvements. "
        "Your output should be a concise task description with acceptance criteria."
    )
    return AssistantAgent(model=model, system_prompt=system_prompt)

