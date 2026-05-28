// ═══════════════════════════════════════════════════════════════
// Example 7: Countdown Loop
// ═══════════════════════════════════════════════════════════════

Master.print("=== Example 7: Countdown ===");

Var.set countdown = 5;

while countdown > 0 do {
    Master.print("Countdown: ", countdown);
    calc countdown - 1 >> countdown;
    wait 1;
};

Master.print("Blast Off!");
wait 1;
Master.print("Done with Example 7");
