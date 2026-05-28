from Mono_py11 import load_rule
import Mono_py11 as mono

# Before loading
print("Before load_rule():")
print(f"  COLLECT_TYPES: {len(mono.COLLECT_TYPES)} items")
print(f"  COLLECT_BRACKETS: {len(mono.COLLECT_BRACKETS)} items")
print(f"  lexer_rule: {mono.lexer_rule is not None}")

# Load the rule
print("\nLoading rule...")
load_rule("./SCrule.json")

# After loading
print("\nAfter load_rule():")
print(f"  COLLECT_TYPES: {len(mono.COLLECT_TYPES)} items")
print(f"  COLLECT_TYPES keys: {list(mono.COLLECT_TYPES.keys())[:5]}...")
print(f"  COLLECT_BRACKETS: {len(mono.COLLECT_BRACKETS)} items")
print(f"  COLLECT_BRACKETS keys: {list(mono.COLLECT_BRACKETS.keys())[:5]}...")
print(f"  lexer_rule: {mono.lexer_rule is not None}")
if mono.lexer_rule:
    print(f"  lexer_rule['keyword'] count: {len(mono.lexer_rule.get('keyword', {}))}")
