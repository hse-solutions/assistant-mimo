import gi

gi.require_version("Atspi", "2.0")
from gi.repository import Atspi


def click_equals(item):
    """Find a visible equals button and request its click action."""

    name = item.get_name() or ""
    role = item.get_role_name()
    states = item.get_state_set()

    is_showing = states.contains(Atspi.StateType.SHOWING)

    if name == "=" and role == "button" and is_showing:
        action_interface = item.get_action_iface()

        if action_interface is not None:
            for index in range(action_interface.get_n_actions()):
                action_name = action_interface.get_action_name(index)

                if action_name == "click":
                    print("Found a visible equals button.")
                    return action_interface.do_action(index)

    for index in range(item.get_child_count()):
        child = item.get_child_at_index(index)

        if child is not None and click_equals(child):
            return True

    return False


def main():
    Atspi.init()
    desktop = Atspi.get_desktop(0)

    for index in range(desktop.get_child_count()):
        application = desktop.get_child_at_index(index)

        if application is None:
            continue

        name = application.get_name() or ""

        if "calculator" in name.lower():
            if click_equals(application):
                print("Click action requested. Check the Calculator window.")
            else:
                print("Could not activate a visible equals button.")
            return

    print("Calculator was not found. Make sure its window is open.")


if __name__ == "__main__":
    main()