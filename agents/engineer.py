import json
import os

def process(ticket):
    """
    The Engineer agent.
    Executes the implementation plan.
    """
    if ticket['status'] == 'PLANNED':
        print("Engineer: Processing PLANNED ticket.")

        # In a real system, you'd use git to create a branch
        ticket['branch'] = f"feature/{ticket['id']}"
        print(f"Engineer: Created branch {ticket['branch']}")

        # Execute the implementation plan
        filepath = "codebase/math.py"
        if "Create a new file `codebase/math.py`." in ticket['implementation_plan']:
            if not os.path.exists("codebase"):
                os.makedirs("codebase")
            with open(filepath, "w") as f:
                f.write("# Initial file created by the Engineer agent.\\n")

        if "Add a function `square(n)` to `codebase/math.py`." in ticket['implementation_plan']:
            with open(filepath, "a") as f:
                f.write("\\ndef square(n):\\n")
                f.write("    return n * n\\n")

        print(f"Engineer: Implemented changes in {filepath}")

        # For now, we'll also create a placeholder for the tests
        test_filepath = "codebase/test_math.py"
        with open(test_filepath, "w") as f:
            f.write("# Tests to be implemented based on the plan:\\n")
            for test in ticket['tests_to_create']:
                f.write(f"# - {test}\\n")

        print(f"Engineer: Created placeholder tests in {test_filepath}")

        ticket['status'] = 'IMPLEMENTED'
        print("Engineer: Ticket implemented.")
    else:
        print(f"Engineer: Received ticket with unexpected status: {ticket['status']}")
    return ticket
