"""
scout.py - a tiny tool to track internship applications.

Usage:
    python scout.py add     # asks you for a role's details and saves it
    python scout.py list    # shows all saved roles in a table
    python scout.py list --status applied   # shows only roles with that status

All roles are stored in a file called roles.json (next to this script).
Only the Python standard library is used, so there is nothing to install.
"""

import json  # read and write the roles.json file
import os  # build the path to roles.json
import sys  # read the command typed after "python scout.py"
from datetime import date  # get today's date for "date added"

# The only statuses a role is allowed to have.
VALID_STATUSES = ["found", "applied", "interview", "offer", "rejected"]

# Keep roles.json in the same folder as this script, so the tool works
# no matter which folder you run it from.
DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "roles.json")


def load_roles():
    """Read all roles from roles.json and return them as a list."""
    # If the file doesn't exist yet (first run), start with an empty list.
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_roles(roles):
    """Write the list of roles back to roles.json."""
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        # indent=2 makes the file easy for humans to read.
        json.dump(roles, file, indent=2)


def ask(prompt, required=True):
    """Ask the user a question. If required, keep asking until they answer."""
    while True:
        answer = input(prompt).strip()  # strip() removes extra spaces
        if answer or not required:
            return answer
        print("  This field can't be empty, please try again.")


def ask_status():
    """Ask for a status and keep asking until it is a valid one."""
    options = "/".join(VALID_STATUSES)  # "found/applied/interview/..."
    while True:
        answer = input(f"Status ({options}) [found]: ").strip().lower()
        if answer == "":
            return "found"  # pressing Enter picks the default
        if answer in VALID_STATUSES:
            return answer
        print(f"  '{answer}' is not a valid status. Choose one of: {options}")


def add_role():
    """Ask for the details of a new role and save it."""
    company = ask("Company: ")
    title = ask("Title: ")
    link = ask("Link (optional): ", required=False)
    status = ask_status()

    # A role is just a dictionary of field names -> values.
    role = {
        "company": company,
        "title": title,
        "link": link,
        "status": status,
        "date_added": date.today().isoformat(),  # e.g. "2026-12-31"
    }

    roles = load_roles()
    roles.append(role)
    save_roles(roles)
    print(f"Saved! You are now tracking {len(roles)} role(s).")


def list_roles(status=None):
    """Print saved roles as a neat table.

    If status is given (e.g. "applied"), only roles with that status are shown.
    """
    roles = load_roles()
    if not roles:
        print("No roles yet. Add one with: python scout.py add")
        return

    # Column headers, and the key in each role dictionary they come from.
    headers = ["#", "Company", "Title", "Status", "Date Added", "Link"]
    keys = ["company", "title", "status", "date_added", "link"]

    # Turn every role into a list of strings (one per column).
    # Numbers come from the full list, so a role keeps the same "#"
    # whether or not you filter.
    rows = []
    for number, role in enumerate(roles, start=1):
        if status is not None and role.get("status") != status:
            continue  # skip roles that don't match the filter
        row = [str(number)] + [str(role.get(key, "")) for key in keys]
        rows.append(row)

    if not rows:
        print(f"No roles with status '{status}'.")
        return

    # Work out how wide each column must be to fit its longest value.
    widths = []
    for col in range(len(headers)):
        longest = max(len(row[col]) for row in rows)
        widths.append(max(longest, len(headers[col])))

    def print_row(values):
        # ljust(width) pads a string with spaces on the right to line it up.
        cells = [value.ljust(width) for value, width in zip(values, widths)]
        print("  ".join(cells).rstrip())

    print_row(headers)
    print_row(["-" * width for width in widths])  # underline the headers
    for row in rows:
        print_row(row)


def main():
    """Look at the command the user typed and run the matching function."""
    # sys.argv is the list of words typed: ["scout.py", "add"]
    args = sys.argv[1:]  # drop "scout.py", keep only the words after it

    if args == ["add"]:
        add_role()
    elif args == ["list"]:
        list_roles()
    elif len(args) == 3 and args[0] == "list" and args[1] == "--status":
        status = args[2].lower()  # so "Applied" works too
        if status not in VALID_STATUSES:
            options = "/".join(VALID_STATUSES)
            print(f"'{args[2]}' is not a valid status. Choose one of: {options}")
            sys.exit(1)
        list_roles(status)
    else:
        print("Usage:")
        print("  python scout.py add                      Add a new role")
        print("  python scout.py list                     Show all roles")
        print("  python scout.py list --status <status>   Show only roles with that status")
        sys.exit(1)


# This line means: only run main() when the file is run directly,
# not when it is imported by another Python file.
if __name__ == "__main__":
    main()
