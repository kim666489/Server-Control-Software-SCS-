# Examples Index

📂 **Server Control Script Language - Examples Collection**

## 📖 Documentation Files

1. **README.md** - ✅ Comprehensive guide and tutorial
   - Basic syntax
   - Variables & Constants
   - For/While loops
   - Data structures
   - SSH commands
   - Best practices
   - Troubleshooting

2. **QUICK_REFERENCE.md** - ✅ Cheat sheet
   - Syntax quick reference
   - Common patterns
   - Tips & tricks
   - File listing

---

## 🎯 Example Scripts (Beginner to Advanced)

### Level 1: Basics

#### `01_basic_for_loop.sc`
Simple for loop example - iterating over an array
```javascript
for num in [1, 2, 3, 4, 5] do {
    Master.print("Number: ", num);
};
```

#### `02_while_loop.sc`
While loop with counter
```javascript
Var.set count = 0;
while count < 5 do {
    Master.print("Count: ", count);
    calc count + 1 >> count;
};
```

#### `03_string_loop.sc`
Loop over string characters
```javascript
for char in "Hello" do {
    Master.print("Char: ", char);
};
```

---

### Level 2: Data Structures

#### `04_map_loop.sc`
Loop over map/object values
```javascript
Var.set config = {host: "localhost", port: 8080};
for value in config do {
    Master.print("Value: ", value);
};
```

#### `08_variables.sc`
Working with variables and constants
```javascript
Var.set name = "Server1";
Const.set MAX_RETRY = 5;
Var.update name = "Server2";
```

---

### Level 3: Intermediate

#### `05_loop_calculation.sc`
Loop with arithmetic calculations
```javascript
for score in [85, 90, 78] do {
    calc score * 1.1 >> adjusted;
    Master.print("Adjusted: ", adjusted);
};
```

#### `07_countdown.sc`
Countdown timer with wait
```javascript
Var.set countdown = 5;
while countdown > 0 do {
    Master.print("Countdown: ", countdown);
    calc countdown - 1 >> countdown;
    wait 1;
};
```

#### `09_calculations.sc`
Various arithmetic operations
```javascript
calc a + b >> sum;
calc a * b >> product;
calc b - a >> difference;
calc b / a >> quotient;
```

---

### Level 4: Advanced

#### `06_nested_loops.sc`
Nested loops - loop within loop
```javascript
for row in [1, 2, 3] do {
    for col in ["A", "B", "C"] do {
        Master.print("Position: ", row, col);
    };
};
```

#### `10_server_processing.sc`
Complex example - processing server list
```javascript
Var.set servers = ["server1", "server2", "server3"];
Var.set config = {timeout: 30, retries: 3};

for server in servers do {
    Master.print("Processing: ", server);
    for value in config do {
        Master.print("  Config: ", value);
    };
};
```

---

## 🚀 How to Run

### Run Single Example
```bash
python ../Runner.py 01_basic_for_loop.sc
```

### Run with Debug Output
```bash
python ../Runner.py 02_while_loop.sc -d
```

### Run All Examples (Bash)
```bash
for script in *.sc; do
    echo "Running $script..."
    python ../Runner.py "$script"
    echo ""
done
```

### Run All Examples (PowerShell)
```powershell
Get-ChildItem *.sc | ForEach-Object {
    Write-Host "Running $_..."
    python ../Runner.py $_
    Write-Host ""
}
```

---

## 📋 Difficulty Progression

1. Start with: `01_basic_for_loop.sc`
2. Then try: `02_while_loop.sc`
3. Continue: `03_string_loop.sc` → `04_map_loop.sc`
4. Move to: `05_loop_calculation.sc`
5. Practice: `06_nested_loops.sc`
6. Learn: `08_variables.sc` → `09_calculations.sc`
7. Master: `07_countdown.sc` → `10_server_processing.sc`

---

## 🎓 Learning Path

```
Beginner
├── Basic Syntax (README.md)
├── 01_basic_for_loop.sc
├── 02_while_loop.sc
└── 03_string_loop.sc
    ↓
Intermediate
├── 04_map_loop.sc
├── 05_loop_calculation.sc
├── 08_variables.sc
└── 09_calculations.sc
    ↓
Advanced
├── 06_nested_loops.sc
├── 07_countdown.sc
└── 10_server_processing.sc
```

---

## 💡 Tips

- ✅ Read README.md first for concepts
- ✅ Use QUICK_REFERENCE.md as cheat sheet
- ✅ Start with simple examples
- ✅ Modify examples to experiment
- ✅ Use debug mode: `python Runner.py script.sc -d`
- ✅ Read comments in scripts

---

## 🔗 Related Files

**In parent directory:**
- `Runner.py` - Main execution engine
- `Mono_py11.py` - Lexer & Normalizer
- `SCrule.json` - Grammar rules
- `setting.json` - Server configuration
- `IMPLEMENTATION_SUMMARY.md` - Technical details

---

## 📊 File Summary

| File | Lines | Focus | Level |
|------|-------|-------|-------|
| 01_basic_for_loop.sc | ~15 | For loops | 1 |
| 02_while_loop.sc | ~15 | While loops | 1 |
| 03_string_loop.sc | ~15 | String iteration | 1 |
| 04_map_loop.sc | ~15 | Map/Object | 2 |
| 05_loop_calculation.sc | ~18 | Math in loops | 2 |
| 06_nested_loops.sc | ~18 | Nested loops | 3 |
| 07_countdown.sc | ~20 | Timers | 2 |
| 08_variables.sc | ~20 | Variables | 2 |
| 09_calculations.sc | ~20 | Arithmetic | 2 |
| 10_server_processing.sc | ~25 | Complex | 3 |

---

**Version**: 1.0  
**Created**: May 2026  
**Last Updated**: May 2026

---

## Quick Links

- 📖 [README.md](README.md) - Full documentation
- ⚡ [QUICK_REFERENCE.md](QUICK_REFERENCE.md) - Cheat sheet
- 📂 [Parent Directory](../) - Main project files
