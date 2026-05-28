// ═══════════════════════════════════════════════════════════════
// Example 10: Complex Example - Process Server List
// ═══════════════════════════════════════════════════════════════

Master.print("=== Example 10: Server List Processing ===");

// Create list of servers
Var.set servers = ["server1", "server2", "server3"];

// Create server config
Var.set config = {
    timeout: 30,
    retries: 3,
    port: 22
};

Master.print("Processing servers...");

for server in servers do {
    Master.print("Server: ", server);
    
    // Print config values
    for value in config do {
        Master.print("  Config: ", value);
    };
    
    wait 1;
};

Master.print("All servers processed");
wait 1;
Master.print("Done with Example 10");
