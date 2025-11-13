import json
import os

def process(ticket):
    """
    The QA agent.
    Verifies the implementation.
    """
    if ticket['status'] == 'IMPLEMENTED':
        print("QA: Processing IMPLEMENTED ticket.")

        # Simulate QA checks
        filepath = "codebase/math.py"
        if not os.path.exists(filepath):
            ticket['status'] = 'NEEDS_REVISION'
            ticket['qa_report'] = f"File {filepath} does not exist."
            print("QA: Revision needed.")
            return ticket

        with open(filepath, "r") as f:
            content = f.read()
            if "def square(n):" not in content:
                ticket['status'] = 'NEEDS_REVISION'
                ticket['qa_report'] = "Function `square(n)` not found in `codebase/math.py`."
                print("QA: Revision needed.")
                return ticket

        # In a real system, you would run the actual tests here
        print("QA: All checks passed.")
        ticket['status'] = 'VERIFIED'
        print("QA: Ticket verified.")
    else:
        print(f"QA: Received ticket with unexpected status: {ticket['status']}")
    return ticket
