import asyncio
from dotenv import load_dotenv
import os

from suggester import build_suggestion_agent
from triage import build_triage_agent
from coder import build_coding_agent
from reviewer import build_reviewer_agent

load_dotenv()
openai_key = os.getenv("OPENAI_API_KEY")

async def main():
    suggestion = build_suggestion_agent(openai_key)
    triage_agent = build_triage_agent(openai_key)
    developer = build_coding_agent(openai_key)
    reviewer = build_reviewer_agent(openai_key)

    while True:
        # Suggestion agent proposes a task
        proposal = await suggestion.ask(
            "Propose the next improvement. Include a category and justification."
        )

        # Triage agent evaluates it
        verdict = await triage_agent.ask(
            f"Evaluate this proposal:\n{proposal}\n\nRespond with Approved or Rejected."
        )

        if verdict.lower().startswith("approved"):
            # Hand to developer and reviewer via a round-robin chat
            agents = [developer, reviewer]
            chat = RoundRobinGroupChat(agents=agents)
            await chat.broadcast(f"Implement this task:\n{proposal}")
            break
        else:
            # Ask for a different proposal
            await suggestion.ask(
                "That proposal was rejected. Please suggest another task."
            )
            continue

if __name__ == "__main__":
    asyncio.run(main())

