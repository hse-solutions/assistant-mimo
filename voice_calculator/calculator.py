import shutil
import subprocess


def open_calculator():
    """Find and start GNOME Calculator."""

    calculator_path = shutil.which("gnome-calculator")

    if calculator_path is None:
        print("Calculator is not found!")
        return False

    try:
        subprocess.Popen([calculator_path])
    except OSError as error:
        print(f"Couldn't start Calculator: {error}")
        return False

    print("Requested Calculator to open.")
    return True


if __name__ == "__main__":
    open_calculator()