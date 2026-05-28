from Mono_py11 import Lexer, load_rule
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

print("Tokens:")
for i, tok in enumerate(tokens):
    print(f"{i}: {tok}")
