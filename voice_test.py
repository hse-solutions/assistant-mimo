import os
from pathlib import Path

# Keep the Hugging Face model cache inside this project.
project_dir = Path(__file__).resolve().parent
os.environ["HF_HOME"] = str(project_dir / ".cache" / "huggingface")

import sounddevice as sd
from neudecide import NeuDecide

TOOLS = [
    {
        "name": "openCalculator",
        "description": "Open the calculator application.",
        "parameters": {
            "type": "object",
            "properties": {},
        },
    },
    {
        "name": "showTime",
        "description": "Show the current time.",
        "parameters": {
            "type": "object",
            "properties": {},
        },
    },
    {
        "name": "openBrowser",
        "description": "Open the web browser.",
        "parameters": {
            "type": "object",
            "properties": {},
        },
    },
]

def main():
    print("Loading model...")
    model = NeuDecide.from_pretrained()

    input("Press Enter, then say a command: ")

    sample_rate = 16000
    seconds = 5

    print("Listening for 5 seconds...")
    recording = sd.rec(
        int(seconds * sample_rate),
        samplerate=sample_rate,
        channels=1,
        dtype="float32",
    )
    sd.wait()

    print("Processing...")
    calls = model.generate(recording[:, 0], TOOLS, sample_rate=sample_rate)

    print("\nSelected action:")
    print(calls)

if __name__ == "__main__":
    main()
