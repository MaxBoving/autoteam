import json

def process(ticket):
    """
    The Suggester agent.
    For this simulation, it just validates the ticket is in the PROPOSED state.
    In a real scenario, this agent would take user input and create the ticket.
    """
    if ticket['status'] == 'PROPOSED':
        print("Suggester: Ticket is valid.")
    else:
        print("Suggester: Ticket is not in PROPOSED state.")
        # In a real system, you might want to raise an error here
    return ticket
