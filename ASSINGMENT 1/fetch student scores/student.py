import requests
import matplotlib.pyplot as plt

url = "https://raw.githubusercontent.com/Ethxmnhz/nt_landing/main/students.json"
headers = {"User-Agent": "ScoresAssignment/1.0 (mnhzspare@gmail.com)"}

response = requests.get(url, headers=headers, timeout=60)
response.raise_for_status()
data = response.json()

print(data)


names = []
scores = []

for student in data:
    name = student.get("name")
    score = student.get("score")

    if name is None or score is None:
        continue  # skip students with missing data

    names.append(name)
    scores.append(float(score))

print("Students loaded:", len(names))
print("First 5 names:", names[:5])
print("First 5 scores:", scores[:5])

if len(scores) == 0:
    print("No scores found, cannot calculate average")
    raise SystemExit

average = sum(scores) / len(scores)

print("Total students:", len(scores))
print("Average score:", round(average, 2))
print("Highest score:", max(scores))
print("Lowest score:", min(scores))

positions = range(len(names))

plt.figure(figsize=(18, 7))
plt.bar(positions, scores, color="steelblue")
plt.axhline(average, color="red", linestyle="--",
            label=f"Average: {average:.2f}")

plt.title("Student Test Scores")
plt.xlabel("Students")
plt.ylabel("Score")
plt.xticks(positions, names, rotation=90, fontsize=6)
plt.legend()
plt.tight_layout()

plt.savefig("scores_chart.png", dpi=150)
plt.show()