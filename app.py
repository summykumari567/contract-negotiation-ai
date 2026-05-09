import re

# Load Contract
with open("sample_contract.txt", "r", encoding="utf-8") as file:
    contract = file.read()

print("\n📄 Contract Loaded Successfully\n")

# Risky Terms Dictionary
risk_terms = {
    "automatic renewal": "Consider adding manual renewal approval.",
    "unlimited liability": "Suggest limiting liability amount.",
    "no termination": "Add termination clause for both parties.",
    "exclusive rights": "Negotiate non-exclusive agreement.",
    "confidential forever": "Add reasonable confidentiality duration."
}

# Analyze Contract
found_risks = []

for term, suggestion in risk_terms.items():
    if re.search(term, contract, re.IGNORECASE):
        found_risks.append((term, suggestion))

# Output Results
if found_risks:
    print("⚠ Unfavorable Terms Detected:\n")

    for term, suggestion in found_risks:
        print(f"❌ Risky Clause: {term}")
        print(f"💡 Counter Proposal: {suggestion}\n")

else:
    print("✅ No major risky clauses detected.")

# Industry Benchmark Suggestions
print("\n📊 Industry Benchmark Suggestions")
print("- Liability should usually be capped.")
print("- Contracts should include termination rights.")
print("- Confidentiality clauses should have time limits.")
print("- Renewal clauses should require consent.")