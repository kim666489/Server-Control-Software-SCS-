// ═══════════════════════════════════════════════════════════════
// Example 4: Loop over Map/Object
// ═══════════════════════════════════════════════════════════════

Master.print("=== Example 4: Map/Object Loop ===");

Var.set config = {host: "localhost", port: 8080, timeout: 30};

for value in config do {
    Master.print("Config Value: ", value);
};

wait 1;
Master.print("Done with Example 4");
