// Example 11: Basic Range Loop
// ทำให้ for loop สามารถใช้ range() ได้
// Examples of using range() with for loops

print "=== Example 1: range(10) - Count from 0 to 9 ===" ;

for i in range(10) do {
    print i ;
} ;

print "" ;
print "=== Example 2: range(1, 6) - Count from 1 to 5 ===" ;

for i in range(1, 6) do {
    print i ;
} ;

print "" ;
print "=== Example 3: Multiply range values ===" ;

for i in range(1, 5) do {
    calc i * 2 ;
} ;

print "" ;
print "=== Example 4: Store in variable ===" ;

Var result ;
for i in range(5) do {
    calc i + 1 >> result ;
    print result ;
} ;

print "" ;
print "All range examples completed!" ;
