import json

def process(ticket):
    """
    The Triage agent.
    Validates the request and assigns a priority.
    """
    if ticket['status'] == 'PROPOSED':
        print("Triage: Processing PROPOSED ticket.")
        # Simulate validation logic
        if ticket['request']:
            ticket['status'] = 'TRIAGED'
            ticket['priority'] = 'P2'  # Assign a default priority
            print("Triage: Ticket triaged and prioritized.")
        else:
            ticket['status'] = 'NEEDS_CLARIFICATION'
            print("Triage: Ticket needs clarification.")
    else:
        print(f"Triage: Received ticket with unexpected status: {ticket['status']}")
    return ticket
