// ═══════════════════════════════════════════════════════════════
// Example 8: Variables and Constants
// ═══════════════════════════════════════════════════════════════

Master.print("=== Example 8: Variables and Constants ===");

// Set variables
Var.set name = "Server1";
Var.set port = 8080;
Var.set timeout = 30;

Master.print("Name: ", name);
Master.print("Port: ", port);
Master.print("Timeout: ", timeout);

// Set constant
Const.set MAX_RETRY = 5;
Master.print("Max Retry: ", MAX_RETRY);

// Update variable
Var.update port = 9000;
Master.print("Updated Port: ", port);

wait 1;
Master.print("Done with Example 8");
