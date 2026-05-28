// ═══════════════════════════════════════════════════════
// Example: For Loops, While Loops, and Data Structures
// ═══════════════════════════════════════════════════════

// ─── Example 1: Create a list ───────────────────────────
Var.set numbers = [1, 2, 3, 4, 5];
Var.set fruits = ["apple", "banana", "orange"];
Master.print("Created list - numbers: ", numbers);
Master.print("Created list - fruits: ", fruits);
wait 1;

// ─── Example 2: For loop over a list ───────────────────
Master.print("=== For Loop Test ===");
for num in numbers do {
    Master.print("Item: ", num);
    calc num * 2 >> doubled;
    Master.print("  Doubled: ", doubled);
};
wait 1;

// ─── Example 3: For loop over strings ──────────────────
Master.print("=== For Loop over String ===");
Var.set message = "Hello";
for char in message do {
    Master.print("Character: ", char);
};
wait 1;

// ─── Example 4: Create and iterate a map ──────────────
Master.print("=== Map Test ===");
Var.set person = {name: "John", age: 30, city: "Bangkok"};
for value in person do {
    Master.print("Value: ", value);
};
wait 1;

// ─── Example 5: While loop with counter ──────────────
Master.print("=== While Loop Test ===");
Var.set counter = 0;
while counter < 5 do {
    Master.print("Counter: ", counter);
    calc counter + 1 >> counter;
};
wait 1;

// ─── Example 6: While loop with condition ───────────
Master.print("=== While Loop with Condition ===");
Var.set countdown = 3;
while countdown > 0 do {
    Master.print("Countdown: ", countdown);
    calc countdown - 1 >> countdown;
};
Master.print("Blast off!");
wait 1;

// ─── Example 7: Nested loops ──────────────────────────
Master.print("=== Nested Loops ===");
Var.set rows = [1, 2, 3];
for row in rows do {
    Master.print("Row: ", row);
    Var.set cols = ["a", "b", "c"];
    for col in cols do {
        Master.print("  Col: ", col);
    };
};
wait 1;

// ─── Example 8: Array with calculations ──────────────
Master.print("=== Array with Calculations ===");
Var.set values = [10, 20, 30, 40];
for val in values do {
    calc val + 5 >> result;
    Master.print("Value + 5: ", result);
};
wait 1;

// ─── Example 9: Conditional in loop ──────────────────
Master.print("=== Conditional in Loop ===");
Var.set items = [1, 2, 3, 4, 5];
for item in items do {
    calc item % 2 >> remainder;
    Master.print("Item: ", item, " (mod 2 = ", remainder, ")");
};

Master.print("=== All Examples Complete ===");
