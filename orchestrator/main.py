import json
import time
import sys
import os

# Add the agents directory to the Python path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'agents'))

# Import the agent modules
import suggester
import triage
import architect
import engineer
import qa

def load_ticket(ticket_path):
    with open(ticket_path, 'r') as f:
        return json.load(f)

def save_ticket(ticket, ticket_path):
    with open(ticket_path, 'w') as f:
        json.dump(ticket, f, indent=2)

def main():
    ticket_path = 'tickets/ticket-001.json'

    # Reset ticket to initial state for a clean run
    initial_state = {
      "id": "ticket-001",
      "status": "PROPOSED",
      "request": "Implement a function to calculate the square of a number.",
      "priority": None,
      "implementation_plan": None,
      "tests_to_create": None,
      "branch": None,
      "qa_report": None
    }
    save_ticket(initial_state, ticket_path)
    if os.path.exists("codebase/math.py"):
        os.remove("codebase/math.py")
    if os.path.exists("codebase/test_math.py"):
        os.remove("codebase/test_math.py")


    ticket = load_ticket(ticket_path)

    print(f"Starting workflow for ticket: {ticket['id']}")
    print(f"Initial status: {ticket['status']}\\n")

    while ticket['status'] not in ['VERIFIED', 'NEEDS_CLARIFICATION']:
        current_status = ticket['status']

        if current_status == 'PROPOSED':
            ticket = triage.process(ticket)
        elif current_status == 'TRIAGED':
            ticket = architect.process(ticket)
        elif current_status == 'PLANNED':
            ticket = engineer.process(ticket)
        elif current_status == 'IMPLEMENTED':
            ticket = qa.process(ticket)
        elif current_status == 'NEEDS_REVISION':
            print(f"Workflow halted. Reason: {ticket['qa_report']}")
            break

        save_ticket(ticket, ticket_path)
        print(f"Status changed to: {ticket['status']}\\n")
        time.sleep(1) # Pause for readability

    print(f"Workflow finished for ticket: {ticket['id']} with final status: {ticket['status']}")
    print("\\nFinal ticket state:")
    print(json.dumps(ticket, indent=2))

if __name__ == "__main__":
    main()
