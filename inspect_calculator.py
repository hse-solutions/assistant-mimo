import gi

gi.require_version("Atspi", "2.0")
from gi.repository import Atspi


def inspect_item(item, depth=0):
    """Print an accessibility item and its children."""

    if depth > 20:
        return

    name = item.get_name() or "(no name)"
    role = item.get_role_name()

    actions = []
    action_interface = item.get_action_iface()

    if action_interface is not None:
        for index in range(action_interface.get_n_actions()):
            actions.append(action_interface.get_action_name(index))

    print(f"{'  ' * depth}Name: {name} | Role: {role} | Actions: {actions}")

    for index in range(item.get_child_count()):
        child = item.get_child_at_index(index)

        if child is not None:
            inspect_item(child, depth + 1)


def main():
    Atspi.init()
    desktop = Atspi.get_desktop(0)

    found = False

    for index in range(desktop.get_child_count()):
        application = desktop.get_child_at_index(index)

        if application is None:
            continue

        name = application.get_name() or ""

        if "calculator" in name.lower():
            print(f"\nFound application: {name}\n")
            inspect_item(application)
            found = True

    if not found:
        print("Calculator was not found in the accessibility list.")
        print("Make sure GNOME Calculator is open, then try again.")


if __name__ == "__main__":
    main()