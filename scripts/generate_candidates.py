
import json
from itertools import permutations

# Load the champion information
with open("champions.json", "r") as file:
    data = json.load(file)

# Extract champion names and normalize them
champions = []

for champion in data["data"].values():
    name = champion["name"].lower()
    name = name.replace(" ", "").replace("'", "").replace(".", "")
    champions.append(name)

# Remove the two names already identified
champions = [
    name for name in champions
    if name not in ("yasuo", "aatrox")
]

# Generate every ordered pair of remaining champions
with open("candidates.txt", "w") as file:
    for first, second in permutations(champions, 2):
        password = "yasuoaatrox" + first + second
        file.write(password + "\n")

print(f"Generated {len(champions) * (len(champions) - 1)} candidates.")
print("Saved candidates to candidates.txt")
