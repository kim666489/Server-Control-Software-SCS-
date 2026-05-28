// ═══════════════════════════════════════════════════════════════
// Example 6: Nested Loops
// ═══════════════════════════════════════════════════════════════

Master.print("=== Example 6: Nested Loops ===");

Var.set rows = [1, 2, 3];

for row in rows do {
    Master.print("Row: ", row);
    
    Var.set cols = ["A", "B", "C"];
    for col in cols do {
        Master.print("  Col: ", col);
    };
};

wait 1;
Master.print("Done with Example 6");
