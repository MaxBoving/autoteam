import asyncio
from dotenv import load_dotenv
import os
import json

from suggester import build_suggestion_agent
from triage import build_triage_agent
from coder import build_coding_agent
from reviewer import build_reviewer_agent
from state import TeamState

load_dotenv()
openai_key = os.getenv("OPENAI_API_KEY")

async def main():
    suggestion_agent = build_suggestion_agent(openai_key)
    triage_agent = build_triage_agent(openai_key)
    coding_agent = build_coding_agent(openai_key)
    reviewer_agent = build_reviewer_agent(openai_key)

    state = TeamState(user_prompt="Propose the next improvement for our application.")

    # Main loop for one full development cycle
    while True:
        # 1. Suggestion Agent
        proposal = await suggestion_agent.ask(json.dumps(state.as_dict()))
        state.plan = proposal
        print(f"--- Suggester proposed: ---\n{state.plan}\n")

        # 2. Triage Agent
        verdict = await triage_agent.ask(json.dumps(state.as_dict()))
        print(f"--- Triage verdict: ---\n{verdict}\n")

        if "approved" not in verdict.lower():
            state.user_prompt = f"That proposal was rejected because '{verdict}'. Please suggest another task."
            continue # Loop back to the suggestion agent

        # Inner loop for code/review cycle
        while True:
            # 3. Coding Agent
            diff = await coding_agent.ask(json.dumps(state.as_dict()))
            state.git_diff = diff
            print(f"--- Coder produced diff: ---\n{state.git_diff}\n")

            # 4. Reviewer Agent
            feedback = await reviewer_agent.ask(json.dumps(state.as_dict()))
            state.review_feedback = feedback
            print(f"--- Reviewer feedback: ---\n{state.review_feedback}\n")

            if "approved" in feedback.lower():
                print("--- Code approved! Ending cycle. ---")
                break # Exit code/review loop
            else:
                print("--- Code rejected. Looping back to coder. ---")
                # The state now contains the feedback, so the coder will see it on the next iteration.

        # End of the outer cycle
        break

if __name__ == "__main__":
    asyncio.run(main())
