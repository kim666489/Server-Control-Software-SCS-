from Mono_py11 import Lexer, Normalizer, load_rule, COLLECT_TYPES, COLLECT_BRACKETS
import Mono_py11 as mono
import json

# Load the rule FIRST
print("Loading rule...")
load_rule("./SCrule.json")
print(f"✓ Loaded. COLLECT_TYPES: {len(mono.COLLECT_TYPES)} items, COLLECT_BRACKETS: {len(mono.COLLECT_BRACKETS)} items")

# Read program.sc
with open("./program.sc", "r", encoding="utf-8") as f:
    source = f.read()

# Tokenize
tokens = Lexer(source).run()
norm = Normalizer(tokens)

print("\n" + "="*60)
print("MANUAL TRACE OF PARSING")
print("="*60)

# Manually trace the first statement
print(f"\nInitial state:")
print(f"  pos=0, token={norm.peek()}")

# First iteration of parse() loop
tok0 = norm.peek()
print(f"\n[parse()] Got token: {tok0}")

rule_func = norm.rules.get(tok0.type)
print(f"[parse()] Found rule for '{tok0.type}': {rule_func is not None}")
print(f"[parse()] Rule keys: {list(rule_func.keys())}")

# Simulate consume
norm.consume()
print(f"[parse()] After consume: pos={norm.pos}, next_token={norm.peek()}")

# Now simulate _walk_rule
print(f"\n[_walk_rule] Starting with Func rule")
print(f"[_walk_rule] Rule node keys: {list(rule_func.keys())}")

for key, child in rule_func.items():
    print(f"\n  Checking key '{key}':")
    tok = norm.peek()
    print(f"    Current token: {tok}")
    print(f"    key == tok.type? {key} == {tok.type if tok else None}: {key == tok.type if tok else False}")
    
    if tok and tok.type == key:
        print(f"    ✓ MATCH! Would consume token and recurse")
        print(f"    Child rule keys: {list(child.keys())}")
        print(f"    Child rule content:")
        for ck, cv in child.items():
            if isinstance(cv, dict):
                print(f"      {ck}: dict with keys {list(cv.keys())}")
            else:
                print(f"      {ck}: {cv}")
        break
    else:
        print(f"    ✗ No match, continue to next key")

print(f"\n" + "="*60)
print(f"After load_rule():")
print(f"COLLECT_TYPES: {len(mono.COLLECT_TYPES)} items - {list(mono.COLLECT_TYPES.keys())[:7]}")
print(f"COLLECT_BRACKETS: {len(mono.COLLECT_BRACKETS)} items - {list(mono.COLLECT_BRACKETS.keys())}")

