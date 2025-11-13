import json

def process(ticket):
    """
    The Architect agent.
    Creates a technical plan for the ticket.
    """
    if ticket['status'] == 'TRIAGED':
        print("Architect: Processing TRIAGED ticket.")
        # Simulate planning logic
        ticket['status'] = 'PLANNED'
        ticket['implementation_plan'] = [
            "Create a new file `codebase/math.py`.",
            "Add a function `square(n)` to `codebase/math.py`.",
            "The function should return the square of the input `n`."
        ]
        ticket['tests_to_create'] = [
            "Test the `square` function with a positive integer.",
            "Test the `square` function with zero.",
            "Test the `square` function with a negative integer."
        ]
        print("Architect: Ticket planned.")
    else:
        print(f"Architect: Received ticket with unexpected status: {ticket['status']}")
    return ticket
