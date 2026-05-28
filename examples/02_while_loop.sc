// ═══════════════════════════════════════════════════════════════
// Example 2: While Loop with Counter
// ═══════════════════════════════════════════════════════════════

Master.print("=== Example 2: While Loop ===");

Var.set count = 0;

while count < 5 do {
    Master.print("Count: ", count);
    calc count + 1 >> count;
};

wait 1;
Master.print("Done with Example 2");
