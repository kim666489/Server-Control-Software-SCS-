// ═══════════════════════════════════════════════════════════════
// Example 9: Arithmetic Calculations
// ═══════════════════════════════════════════════════════════════

Master.print("=== Example 9: Calculations ===");

// Basic calculations
Var.set a = 10;
Var.set b = 20;

calc a + b >> sum;
Master.print(a, " + ", b, " = ", sum);

calc a * b >> product;
Master.print(a, " * ", b, " = ", product);

calc b - a >> difference;
Master.print(b, " - ", a, " = ", difference);

calc b / a >> quotient;
Master.print(b, " / ", a, " = ", quotient);

wait 1;
Master.print("Done with Example 9");
