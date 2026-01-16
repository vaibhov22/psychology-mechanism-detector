from pipeline import run_pipeline

text = input("Enter your text: ")

result = run_pipeline(text)

print("\n--- Detected Mechanisms ---")
for k, v in result["mechanism_probabilities"].items():
    if v > 0.3:
        print(f"{k}: {v:.2f}")

print("\n--- Selected Actions ---")
for a in result["actions"]:
    print("-", a)

print("\n--- Suggested Responses ---")
for r in result["responses"]:
    print("-", r)
