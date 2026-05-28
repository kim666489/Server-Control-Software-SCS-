from Mono_py11 import Lexer, Normalizer, load_rule
import json

# Load the rule
load_rule("./SCrule.json")

# Read program.sc
with open("./program.sc", "r", encoding="utf-8") as f:
    source = f.read()

# Tokenize
tokens = Lexer(source).run()
norm = Normalizer(tokens)

# Manually check parsing logic
print("First few tokens:")
for i in range(5):
    tok = norm.peek(i)
    print(f"  {i}: {tok}")

print("\n" + "="*50)

# Check rule for first token
tok0 = norm.peek()
print(f"\nFirst token: {tok0}")
print(f"Token type: {tok0.type!r}")

rule = norm.rules.get(tok0.type)
print(f"Rule for '{tok0.type}': {rule is not None}")

if rule:
    print(f"Rule keys: {list(rule.keys())}")
    
    # Check if the rule has the expected structure
    for key, value in rule.items():
        print(f"  {key}: {list(value.keys()) if isinstance(value, dict) else value}")
