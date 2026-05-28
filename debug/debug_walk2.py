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

# Position after consuming 'Func'
norm.pos = 1
print("After consuming 'Func':")
print(f"  pos={norm.pos}, token={norm.peek()}")

# Consume 'def'
norm.consume()
print(f"\nAfter consuming 'def':")
print(f"  pos={norm.pos}, token={norm.peek()}")

# Get the child rule
rule_func = norm.rules.get('Func')
child_rule = rule_func['def']
print(f"\nChild rule for 'def': {child_rule}")

# The next key should be 'collectauto'
print(f"\n--- Second level rule (after consuming 'def') ---")
print(f"Child rule keys: {list(child_rule.keys())}")

for key, child in child_rule.items():
    print(f"\nKey: '{key}'")
    if key in mono.COLLECT_TYPES:
        print(f"  This is a collect type!")
        allowed = mono.COLLECT_TYPES[key]
        print(f"  Allowed types: {allowed if allowed else 'None'}")
        
        tok = norm.peek()
        print(f"  Current token: {tok}")
        if tok and allowed and tok.type in allowed:
            print(f"  ✓ Current token is allowed for collection!")
        elif tok and allowed is None:
            print(f"  ✓ Collection has no restrictions (None)")
        else:
            print(f"  ✗ Current token is NOT allowed")
    else:
        print(f"  Not a collect type")
    
    print(f"  Child value: {str(child)[:80]}...")

print(f"\n" + "="*60)
print("COLLECT_TYPES['collectauto']:")
print(f"  {mono.COLLECT_TYPES.get('collectauto', 'NOT FOUND')}")
