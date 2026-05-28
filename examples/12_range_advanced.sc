// Example 12: Advanced Range with Step
// ทำให้ range มีขั้นตอนได้
// Using range() with custom step values

print "=== Example 1: range(0, 10, 2) - Even numbers 0-8 ===" ;

for i in range(0, 10, 2) do {
    print i ;
} ;

print "" ;
print "=== Example 2: range(0, 20, 5) - Count by 5s ===" ;

for i in range(0, 20, 5) do {
    print i ;
} ;

print "" ;
print "=== Example 3: range(1, 8, 3) - Odd step ===" ;

for i in range(1, 8, 3) do {
    print i ;
} ;

print "" ;
print "=== Example 4: Create power of 2 list ===" ;

Var result ;
for i in range(0, 5) do {
    calc 2 * i >> result ;
    print result ;
} ;

print "" ;
print "=== Example 5: Multiply by position ===" ;

for pos in range(1, 6) do {
    calc pos * pos >> result ;
    print result ;
} ;

print "" ;
print "Advanced range examples completed!" ;
