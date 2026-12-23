import os
from pathlib import Path

# Use the model downloaded inside this project.
PROJECT_DIR = Path(__file__).resolve().parent
os.environ["HF_HOME"] = str(PROJECT_DIR / ".cache" / "huggingface")

import shutil
import subprocess
from datetime import datetime

import sounddevice as sd
from neudecide import NeuDecide

TOOLS = [
    {
        "name": "openCalculator",
        "description": "Open the calculator application.",
        "parameters": {"type": "object", "properties": {}},
    },
    {
        "name": "showTime",
        "description": "Show the current time.",
        "parameters": {"type": "object", "properties": {}},
    },
    {
        "name": "openBrowser",
        "description": "Open the web browser.",
        "parameters": {"type": "object", "properties": {}},
    },
]


def open_calculator():
    # Try a few calculator apps commonly available on Linux.
    for app in ("gnome-calculator", "kcalc", "mate-calc"):
        executable = shutil.which(app)
        if executable:
            subprocess.Popen([executable])
            print("Calculator opened.")
            return

    print("No supported calculator application was found.")


def show_time():
    print("Current time:", datetime.now().strftime("%I:%M %p"))


def open_browser():
    executable = shutil.which("xdg-open")
    if not executable:
        print("Could not find xdg-open.")
        return

    subprocess.Popen([executable, "https://www.google.com"])
    print("Opening the browser.")


ACTIONS = {
    "openCalculator": open_calculator,
    "showTime": show_time,
    "openBrowser": open_browser,
}


def main():
    print("\n=== DESKTOP VOICE ASSISTANT ===")
    print("Loading NeuDecide...")
    model = NeuDecide.from_pretrained()
    print("Model ready.")

    while True:
        choice = input("\nPress Enter to speak, or type q to quit: ").strip().lower()
        if choice == "q":
            print("Goodbye!")
            break

        print("Listening for 5 seconds...")
        recording = sd.rec(
            5 * 16000,
            samplerate=16000,
            channels=1,
            dtype="float32",
        )
        sd.wait()

        print("Processing...")
        calls = model.generate(recording[:, 0], TOOLS, sample_rate=16000)

        if not calls:
            print("No action was selected. Please try again.")
            continue

        for call in calls:
            name = call.get("name")
            arguments = call.get("arguments")

            # Only run known actions that have no arguments.
            if name not in ACTIONS or arguments != {}:
                print("Invalid or unsupported action:", call)
                continue

            print(f"\nSelected action: {name}")
            confirm = input("Run this action? (y/n): ").strip().lower()

            if confirm == "y":
                try:
                    ACTIONS[name]()
                except OSError as error:
                    print("Could not run the action:", error)
            else:
                print("Action cancelled.")


if __name__ == "__main__":
    main()
