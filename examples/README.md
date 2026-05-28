# Server Control Script Language - Examples

ตัวอย่างการใช้งาน Script Language สำหรับ Server Control

## 📋 สารบัญ

1. [เริ่มต้น](#เริ่มต้น)
2. [Basic Syntax](#basic-syntax)
3. [Variables & Constants](#variables--constants)
4. [For Loops](#for-loops)
5. [While Loops](#while-loops)
6. [Data Structures](#data-structures)
7. [SSH Commands](#ssh-commands)
8. [Advanced Examples](#advanced-examples)

---

## เริ่มต้น

### การรัน Script

```bash
# โหลด Python environment
cd Server_Control
source .venv/bin/activate  # Linux/Mac
# หรือ
.\.venv\Scripts\Activate.ps1  # Windows

# รัน script
python Runner.py script_name.sc

# Debug mode
python Runner.py script_name.sc -d
```

### ไฟล์ที่จำเป็น

- `Runner.py` - Main execution engine
- `Mono_py11.py` - Lexer & Normalizer
- `SCrule.json` - Grammar configuration
- `setting.json` - Node/Server configuration

---

## Basic Syntax

### โครงสร้างพื้นฐาน

```javascript
// Comments - เริ่มต้นด้วย //
/* Multi-line comments */

// Print output
Master.print("Hello World");

// Wait/Sleep
wait 2;  // หยุด 2 วินาที

// End of statement
;  // ต้องลงท้ายด้วย semicolon เสมอ
```

---

## Variables & Constants

### สร้าง Variable

```javascript
// Set new variable
Var.set name = "Server1";
Var.set count = 10;
Var.set score = 95.5;
Var.set active = true;

// Update existing variable
Var.update count = 20;

// Delete variable
Var.delete name;

// Print variables
Var.print;
```

### สร้าง Constant

```javascript
// Set constant (ไม่สามารถเปลี่ยนได้)
Const.set MAX_RETRY = 5;
Const.set API_URL = "http://localhost:8080";

// ใช้ constant ใน variable
Var.set attempts = MAX_RETRY;
```

### ใช้ Variable ใน Expression

```javascript
Var.set a = 10;
Var.set b = 20;
calc a + b >> result;
Master.print("Result: ", result);  // Output: Result: 30
```

---

## For Loops

### ลูปผ่าน Array

```javascript
// สร้าง array
Var.set numbers = [1, 2, 3, 4, 5];

// ลูปผ่าน array
for num in numbers do {
    Master.print("Number: ", num);
};

// Output:
// Number: 1
// Number: 2
// Number: 3
// Number: 4
// Number: 5
```

### ลูปผ่าน String

```javascript
Var.set message = "Hello";

for char in message do {
    Master.print("Char: ", char);
};

// Output:
// Char: H
// Char: e
// Char: l
// Char: l
// Char: o
```

### ลูปผ่าน Map/Object

```javascript
Var.set config = {host: "localhost", port: 8080, timeout: 30};

for value in config do {
    Master.print("Value: ", value);
};

// Output:
// Value: localhost
// Value: 8080
// Value: 30
```

### ลูปพร้อมคำนวณ

```javascript
Var.set scores = [85, 90, 78, 92];

for score in scores do {
    calc score * 1.1 >> adjusted;
    Master.print("Original: ", score, " → Adjusted: ", adjusted);
};

// Output:
// Original: 85 → Adjusted: 93.5
// Original: 90 → Adjusted: 99.0
// Original: 78 → Adjusted: 85.8
// Original: 92 → Adjusted: 101.2
```

---

## While Loops

### Simple Counter Loop

```javascript
Var.set count = 0;

while count < 5 do {
    Master.print("Count: ", count);
    calc count + 1 >> count;
};

// Output:
// Count: 0
// Count: 1
// Count: 2
// Count: 3
// Count: 4
```

### Countdown Loop

```javascript
Var.set countdown = 3;

while countdown > 0 do {
    Master.print("Countdown: ", countdown);
    calc countdown - 1 >> countdown;
};

Master.print("Blast off!");

// Output:
// Countdown: 3
// Countdown: 2
// Countdown: 1
// Blast off!
```

### Loop with Comparison

```javascript
Var.set score = 100;

while score >= 40 do {
    Master.print("Score: ", score);
    calc score - 10 >> score;
};

// Output:
// Score: 100
// Score: 90
// Score: 80
// Score: 70
// Score: 60
// Score: 50
// Score: 40
```

### Retry Loop

```javascript
Var.set attempt = 1;

while attempt <= 3 do {
    Master.print("Attempt: ", attempt);
    calc attempt + 1 >> attempt;
    wait 1;
};

Master.print("Retry completed");
```

---

## Data Structures

### Arrays

```javascript
// สร้าง array
Var.set numbers = [1, 2, 3, 4, 5];
Var.set fruits = ["apple", "banana", "orange"];
Var.set mixed = [1, "hello", 3.14];

// ใช้ใน loop
for item in numbers do {
    Master.print(item);
};

// ใช้ใน calculation
for num in numbers do {
    calc num * 2 >> doubled;
    Master.print("Doubled: ", doubled);
};
```

### Maps/Objects

```javascript
// สร้าง map
Var.set person = {
    name: "John",
    age: 30,
    city: "Bangkok"
};

Var.set server = {
    host: "192.168.1.100",
    port: 22,
    timeout: 30
};

// ใช้ใน loop
for value in person do {
    Master.print("Value: ", value);
};
```

### Nested Structures

```javascript
// Array of objects
Var.set users = [
    {name: "Alice", age: 25},
    {name: "Bob", age: 30},
    {name: "Charlie", age: 35}
];

for user in users do {
    Master.print("User: ", user);
};
```

---

## SSH Commands

### ตรวจสอบ Node Status

```javascript
// ตรวจสอบ node เดียว
Check.node server1;

// ตรวจสอบทุก node
Check.all;

// ผลลัพธ์เก็บใน variable <node_name>_online
if server1_online == "true" do {
    Master.print("Server1 is online");
};
```

### รันคำสั่ง SSH

```javascript
// ส่งคำสั่งไปยัง node
Server.execto << server1 : "ls -la" ;
Server.execto << server1 : "pwd" ;
Server.execto << server1 : "df -h" ;
```

### Upload/Download File

```javascript
// Upload file
Fs.getnode server1 : local_path : remote_path << to ;

// Download file
Fs.getnode server1 : local_path : remote_path << back ;
```

---

## Advanced Examples

### Example 1: Loop through Servers

```javascript
// ลูปผ่าน list of servers
Var.set servers = ["server1", "server2", "server3"];

for server in servers do {
    Master.print("Connecting to: ", server);
    Check.node server;
    wait 1;
};
```

### Example 2: Batch Calculate

```javascript
// คำนวณสำหรับ array
Var.set values = [10, 20, 30, 40, 50];
Var.set total = 0;

for val in values do {
    calc val + 5 >> adjusted;
    Master.print("Adjusted: ", adjusted);
};
```

### Example 3: Retry with Limit

```javascript
Var.set retry_count = 0;
Var.set max_retry = 3;

while retry_count < max_retry do {
    Master.print("Retry attempt: ", retry_count);
    Check.node server1;
    calc retry_count + 1 >> retry_count;
    wait 2;
};

Master.print("Retry completed");
```

### Example 4: Process Server Config

```javascript
Var.set config = {
    host: "192.168.1.100",
    port: 22,
    username: "admin",
    timeout: 30
};

for value in config do {
    Master.print("Config value: ", value);
};

// Output:
// Config value: 192.168.1.100
// Config value: 22
// Config value: admin
// Config value: 30
```

### Example 5: Nested Loops

```javascript
Var.set rows = [1, 2, 3];

for row in rows do {
    Master.print("Row: ", row);
    
    Var.set cols = ["A", "B", "C"];
    for col in cols do {
        Master.print("  Col: ", col);
    };
};

// Output:
// Row: 1
//   Col: A
//   Col: B
//   Col: C
// Row: 2
//   Col: A
//   Col: B
//   Col: C
// Row: 3
//   Col: A
//   Col: B
//   Col: C
```

### Example 6: Error Handling with Retry

```javascript
Var.set attempts = 0;
Var.set success = false;

while attempts < 3 do {
    Master.print("Attempt: ", attempts);
    
    // Try to connect
    Check.node server1;
    
    calc attempts + 1 >> attempts;
    wait 1;
};

Master.print("Process completed after ", attempts, " attempts");
```

---

## 🎯 Best Practices

### ✅ ทำให้ดี

```javascript
// ใช้ชื่อ variable ที่ชัดเจน
Var.set server_count = 5;

// เพิ่ม comments
// Check all servers online status
Check.all;

// ใช้ constants สำหรับค่าคงที่
Const.set MAX_RETRY = 3;

// ใช้ meaningful names ใน loop
for server in server_list do {
    Master.print("Processing: ", server);
};
```

### ❌ หลีกเลี่ยง

```javascript
// ชื่อ variable ไม่ชัดเจน
Var.set x = 5;

// ไม่เพิ่ม comments
Check.all;

// Loop ที่ยาวเกินไป
for item in items do {
    // ... code ยาว 100 บรรทัด
};
```

---

## 📚 Operators

### Comparison Operators

```javascript
==   // equal
!=   // not equal
<    // less than
>    // greater than
<=   // less than or equal
>=   // greater than or equal
```

### Arithmetic Operators

```javascript
+    // addition
-    // subtraction
*    // multiplication
/    // division
```

---

## 🔧 Troubleshooting

### Loop ไม่ทำงาน

```javascript
// ❌ ผิด - ลืม do keyword
for item in items {
    Master.print(item);
};

// ✅ ถูก
for item in items do {
    Master.print(item);
};
```

### Variable ไม่พบ

```javascript
// ❌ ผิด - สร้าง variable ผิดชื่อ
Var.set name = "John";
Master.print(user_name);  // ไม่พบ

// ✅ ถูก
Var.set name = "John";
Master.print(name);  // พบ
```

### Infinite Loop

```javascript
// ⚠️ ระวัง - While loop มี max 10,000 iterations
Var.set i = 0;
while i >= 0 do {  // ❌ i จะเพิ่มขึ้นเสมอ
    calc i + 1 >> i;
};

// ✅ ถูก
Var.set i = 0;
while i < 5 do {   // มี condition ที่ชัดเจน
    calc i + 1 >> i;
};
```

---

## 📞 Running Examples

### Simple Example

```bash
python Runner.py simple_loop_test.sc
```

### Extended Examples

```bash
python Runner.py example_loops.sc -d
```

### Debug Mode

```bash
python Runner.py your_script.sc -d
```

---

## 🔗 Related Files

- [IMPLEMENTATION_SUMMARY.md](../IMPLEMENTATION_SUMMARY.md) - Implementation details
- [LOOPS_DOCUMENTATION.md](../LOOPS_DOCUMENTATION.md) - Loop documentation
- [SCrule.json](../SCrule.json) - Grammar rules
- [Runner.py](../Runner.py) - Main execution engine

---

## 📝 Notes

- ทุก statement ต้องลงท้ายด้วย `;`
- Code block ต้องครอบด้วย `{ }`
- `do` keyword บังคับใช้ก่อน code block
- While loop มี max iterations 10,000 เพื่อป้องกัน infinite loop
- Variable scope ถูกสร้างและลบอัตโนมัติตามความจำเป็น

---

**Version**: 1.0  
**Last Updated**: May 2026  
**Language**: Thai/English Mixed
