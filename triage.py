from dotenv import load_dotenv
import os
from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient

load_dotenv()

def build_triage_agent(api_key) -> AssistantAgent:
    """Creates a triage/PM agent that evaluates proposed tasks."""
    model = OpenAIChatCompletionClient(api_key=api_key)

    system_prompt = (
        "You are the Engineering Manager. You will be given a JSON object with the "
        "current application state, including a proposed task. Decide whether "
        "the task should move forward. Evaluate the stated category and "
        "justification. Approve tasks that clearly improve performance, "
        "security, UX, feature set or maintainability with a good impact/effort "
        "ratio. Reject tasks that are vague, risky, low-value or miscategorized. "
        "Respond with 'Approved' or 'Rejected' followed by a brief explanation."
    )

    return AssistantAgent(model=model, system_prompt=system_prompt)

