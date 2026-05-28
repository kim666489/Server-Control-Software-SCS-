// ═══════════════════════════════════════════════════════
// Documentation: For Loops, While Loops, and Data Structures
// ═══════════════════════════════════════════════════════

LOOP SYNTAX:
════════════

1. FOR LOOP - Iterate over lists, arrays, maps, or strings
   ─────────────────────────────────────────────────────
   
   Syntax: for <variable> in <collection> do { <code> } ;
   
   Examples:
   
   // Loop over array
   for num in [1, 2, 3, 4, 5] do {
       Master.print("Number: ", num);
   };
   
   // Loop over variable containing list
   Var.set items = ["a", "b", "c"];
   for item in items do {
       Master.print("Item: ", item);
   };
   
   // Loop over string (iterates characters)
   for char in "Hello" do {
       Master.print("Char: ", char);
   };
   
   // Loop over map/object (iterates values)
   Var.set data = {x: 10, y: 20, z: 30};
   for val in data do {
       Master.print("Value: ", val);
   };


2. WHILE LOOP - Repeat while condition is true
   ─────────────────────────────────────────────
   
   Syntax: while <condition> do { <code> } ;
   
   Examples:
   
   // Counter loop
   Var.set i = 0;
   while i < 10 do {
       Master.print("Count: ", i);
       calc i + 1 >> i;
   };
   
   // Countdown
   Var.set n = 5;
   while n > 0 do {
       Master.print("Countdown: ", n);
       calc n - 1 >> n;
   };
   
   // Condition with comparison
   Var.set score = 50;
   while score >= 40 do {
       Master.print("Score: ", score);
       calc score - 10 >> score;
   };


DATA STRUCTURES:
════════════════

1. ARRAYS/LISTS
   ─────────────
   
   Create: Var.set mylist = [1, 2, 3, 4, 5];
   Create: Var.set names = ["Alice", "Bob", "Charlie"];
   
   Use in loop:
   for item in mylist do {
       Master.print("Item: ", item);
   };


2. MAPS/OBJECTS
   ─────────────
   
   Create: Var.set config = {host: "localhost", port: 8080};
   Create: Var.set user = {name: "John", age: 30, city: "Bangkok"};
   
   Use in loop:
   for value in config do {
       Master.print("Value: ", value);
   };


3. STRINGS
   ────────
   
   Create: Var.set text = "Hello";
   
   Loop over characters:
   for char in text do {
       Master.print("Char: ", char);
   };


PRACTICAL EXAMPLES:
═══════════════════

// Process each server
Var.set servers = ["server1", "server2", "server3"];
for server in servers do {
    Master.print("Processing: ", server);
    Server.execto << server : "ls -la" ;
};

// Retry mechanism with while loop
Var.set attempts = 0;
while attempts < 3 do {
    Master.print("Attempt: ", attempts);
    calc attempts + 1 >> attempts;
};

// Calculation over array
Var.set scores = [85, 90, 78, 92];
for score in scores do {
    calc score * 1.1 >> adjusted;
    Master.print("Adjusted score: ", adjusted);
};

// Multi-dimensional processing
Var.set configs = [{name: "config1"}, {name: "config2"}];
for config in configs do {
    for val in config do {
        Master.print("Config value: ", val);
    };
};


NOTES:
══════

✓ For loop automatically creates/overwrites the iterator variable
✓ For loop restores the iterator value after completion
✓ While loop supports all comparison operators: ==, !=, <, >, <=, >=
✓ Loops can be nested
✓ Both loops work with data in variables or literals
✓ The 'do' keyword is required before the code block
✓ Code blocks are wrapped in { }
✓ Statements end with ;
