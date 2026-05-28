from Mono_py11 import Lexer, Normalizer, load_rule
import Mono_py11 as mono

# Load the rule
load_rule("./SCrule.json")

# Read program.sc
with open("./program.sc", "r", encoding="utf-8") as f:
    source = f.read()

# Tokenize
tokens = Lexer(source).run()
norm = Normalizer(tokens)

print("="*60)
print("DETAILED TRACE OF _walk_rule")
print("="*60)

# Manually trace the first rule
norm.pos = 1  # After consuming 'Func', position is at 'def'
rule_func = norm.rules.get('Func')

print(f"\nStarting _walk_rule with 'Func' rule")
print(f"Token position: {norm.pos}")
print(f"Current token: {norm.peek()}")
print(f"Rule keys: {list(rule_func.keys())}")

# Manually iterate through the rule tree
print(f"\n--- Iterating through rule keys ---")
for key, child in rule_func.items():
    print(f"\nKey: '{key}'")
    print(f"  Type: {type(child)}")
    print(f"  Child: {str(child)[:100]}")
    
    tok = norm.peek()
    if tok is None:
        print(f"  Token: None (EOF)")
        continue
    
    print(f"  Current token: {tok}")
    print(f"  Match? {key == tok.type}")
    
    # Check if key is a collect type
    if key in mono.COLLECT_TYPES:
        print(f"  '{key}' is a collect type")
        allowed = mono.COLLECT_TYPES[key]
        print(f"  Allowed token types: {allowed if allowed else 'any'}")
    
    # Check if key matches token type
    if tok and tok.type == key:
        print(f"  ✓ Token type matches key!")
        break
    elif key in mono.COLLECT_TYPES:
        print(f"  This is a collect mode, not a literal key match")
        break
    else:
        print(f"  ✗ No match")

print(f"\n" + "="*60)
print(f"COLLECT_TYPES contents:")
for k, v in list(mono.COLLECT_TYPES.items())[:5]:
    print(f"  {k}: {v}")
