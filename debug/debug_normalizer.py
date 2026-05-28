from Mono_py11 import Lexer, Normalizer, load_rule
import json

# Load the rule
load_rule("./SCrule.json")

# Read program.sc
with open("./program.sc", "r", encoding="utf-8") as f:
    source = f.read()

print("Source code:")
print(source)
print("\n" + "="*50 + "\n")

# Tokenize
tokens = Lexer(source).run()
print(f"Lexer output: {len(tokens)} tokens")

# Create normalizer
norm = Normalizer(tokens)
print(f"Normalizer filtered to: {len(norm.tokens)} tokens")

print("\nFiltered tokens:")
for i, tok in enumerate(norm.tokens):
    print(f"{i}: {tok}")

print("\n" + "="*50)
print(f"Rules available: {list(norm.rules.keys())}")
