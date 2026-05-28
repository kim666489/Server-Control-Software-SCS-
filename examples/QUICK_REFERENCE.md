# Quick Reference Guide

## Syntax Cheat Sheet

### Comments
```javascript
// Single line comment
/* Multi-line comment */
```

### Output
```javascript
Master.print("Hello");
Master.print("Name: ", name);
```

### Variables
```javascript
Var.set x = 10;
Var.update x = 20;
Var.delete x;
Var.print;  // Show all variables
```

### Constants
```javascript
Const.set MAX = 100;
```

### For Loop
```javascript
for item in array do {
    // code
};
```

### While Loop
```javascript
while condition do {
    // code
};
```

### Calculations
```javascript
calc 10 + 20 >> result;
calc a * b >> product;
```

### Wait/Sleep
```javascript
wait 5;  // 5 seconds
```

### Data Structures
```javascript
Var.set list = [1, 2, 3];
Var.set map = {key: value, name: "John"};
Var.set text = "Hello";
```

### Check Server
```javascript
Check.node server1;
Check.all;
```

### SSH Commands
```javascript
Server.execto << server1 : "command" ;
```

### File Transfer
```javascript
Fs.getnode server1 : local : remote << to ;      // Upload
Fs.getnode server1 : local : remote << back ;    // Download
```

---

## Operators

### Comparison
- `==` Equal
- `!=` Not equal
- `<` Less than
- `>` Greater than
- `<=` Less or equal
- `>=` Greater or equal

### Arithmetic
- `+` Addition
- `-` Subtraction
- `*` Multiplication
- `/` Division

---

## Common Patterns

### Loop with Counter
```javascript
Var.set i = 0;
while i < 10 do {
    Master.print(i);
    calc i + 1 >> i;
};
```

### Process Array
```javascript
Var.set items = [1, 2, 3];
for item in items do {
    Master.print(item);
};
```

### Loop with Condition
```javascript
Var.set score = 100;
while score >= 50 do {
    Master.print(score);
    calc score - 10 >> score;
};
```

### Nested Loops
```javascript
for i in [1, 2, 3] do {
    for j in [4, 5, 6] do {
        Master.print(i, " - ", j);
    };
};
```

---

## Debugging

### Enable Debug Mode
```bash
python Runner.py script.sc -d
```

### Print All Variables
```javascript
Var.print;
```

### Print Output
```javascript
Master.print("Value: ", x);
```

---

## Files

| File | Purpose |
|------|---------|
| `01_basic_for_loop.sc` | Simple for loop |
| `02_while_loop.sc` | While loop example |
| `03_string_loop.sc` | Loop over strings |
| `04_map_loop.sc` | Loop over maps |
| `05_loop_calculation.sc` | Loop with math |
| `06_nested_loops.sc` | Nested loops |
| `07_countdown.sc` | Countdown timer |
| `08_variables.sc` | Variable management |
| `09_calculations.sc` | Arithmetic operations |
| `10_server_processing.sc` | Complex example |

---

## Tips & Tricks

✅ Always end statements with `;`
✅ Use meaningful variable names
✅ Add comments for clarity
✅ Test loops with small data first
✅ Use `Var.print` to debug variables
✅ Remember `do` keyword is required for loops

❌ Don't create infinite loops (max 10,000 iterations)
❌ Don't forget to increment counter in while loop
❌ Don't use reserved keywords as variable names
❌ Don't forget semicolons

---

## Running Examples

```bash
# Run specific example
python Runner.py ../examples/01_basic_for_loop.sc

# Run with debug
python Runner.py ../examples/01_basic_for_loop.sc -d

# Run all examples
for f in *.sc; do python ../Runner.py "$f"; done
```
