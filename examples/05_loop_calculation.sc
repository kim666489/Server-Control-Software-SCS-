// ═══════════════════════════════════════════════════════════════
// Example 5: Loop with Calculations
// ═══════════════════════════════════════════════════════════════

Master.print("=== Example 5: Loop with Calculations ===");

Var.set scores = [85, 90, 78, 92];

for score in scores do {
    calc score * 1.1 >> adjusted;
    Master.print("Original: ", score, " → Adjusted: ", adjusted);
};

wait 1;
Master.print("Done with Example 5");
