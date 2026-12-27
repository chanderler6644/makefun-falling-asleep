# One-line entry: the funniest excuse for falling asleep in a meeting.
import os

ENTRY = "I wasn't asleep; I was buffering the moment this meeting became an email, and my eyelids were just the loading screen."

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
print(ENTRY)  # also shown on stdout
