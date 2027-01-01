# Introduction

SWS(Super Windows File Manager Script) is the script file of SW(Super Windows File Manager). You can run it in the cmd of SW, without other settings.

## Basic Tutorial

### Assignment

> No assignment, no language. All languages have variables, even Brainfuck.

When you declare a variable, its type is fixed, but its value can still change.

```sws
int a = 0; // Integer
long a = 0L; // Long integer
float a = 0F; // Floating-point number
double a = 0D; // Double precision floating-point number
bool a = true; // Boolean
str a = "Hi"; // String
```

When you want to allow non-ASCII characters to appear in your string, you need to specify the encoding first; otherwise, incorrect output will be displayed:

```sws
#use-type UTF-8
str a = "This can support 汉语, ひらがな, etc."
```

We also support escape char. All supported escape characters are as follows:

```sws
str escapeChar = "\n\r\a\0\t\"\\\'";
str unicodeChar = "\u54C7\U01F61C";
str charEscape = "\xFE\XFF";
```

### Numerical computation

Digital operations encompass a variety of types. When the types are not uniform, they are automatically downgraded:

> Level hierarchy: Int > Long > Float > Double

Double has the lowest level.

```sws
int a = 7;
int b = 5;

int c = a + b; // Add
int d = a - b; // Sub
int e = a * b; // Mul
int f = a / b; // Exactly divisible, round down to zero
float g = a / trans_type(b, float); // Div
int h = a % b; // Take the remainder.

// The symbol for remainder is `xor(a, b)`, if "+" is 0 and "-" is 1
```

### IO

#### Print

Use print directly for output.

```sws
print(0); // 0
```

It can contain multiple parameters, and the output will concatenate all the parameters directly:

```sws
print("He", "llo"); // "Hello", not "He llo"
```

Use a dollar sign directly after the variable to control the output:

```sws
double a = 4.5015;

print(a$s2); // Output "4.50", with two decimal places retained (rounding off)
print(a$e2); // Output "4.5", retain two significant digits (rounding off)

print(a$s2f); // Output "4.50", with two decimal places retained (floor)
print(a$e2f); // Output "4.5", retain two significant digits (floor)

print(a$s2c); // Output "4.50", with two decimal places retained (ceil)
print(a$e2c); // Output "4.5", retain two significant digits (ceil)
```

Abbreviation logic:

- s: **s**ave digits
- e: Retain **e**ffective numbers
- f: **f**loor
- c: **c**eil

#### Input

Read the entire line where the cursor is currently located from the console:

```sws
str ipt = readline();
```

Read the value of the last byte in the console:

```sws
int ipt = readlastbyte();
```

Find and extract the first number from the first character of the line where the cursor is currently located:

```sws
// Line: jdkwnDhs19jkd35ldm
int ipt = readnum();
print(ipt); // 19
```

### Conditional judgment

Grammar: 

```sws
if (func())
{
    // ...
}

ifelse (func())
{
    // true
}
{
    // false
}
```

`func` can be:

- `ge(x, y, z, ...)`: `x >= y >= z >= ...`
- `le(x, y, z, ...)`: `x <= y <= z <= ...`
- `gt(x, y, z, ...)`: `x > y > z > ...`
- `lt(x, y, z, ...)`: `x < y < z < ...`
- `eq(x, y, z, ...)`: `x == y == z == ...`
- `ne(x, y, z, ...)`: `x != y != z != ...`
- `and(x, y, ...)`: `x && y && ...`
- `or(x, y, ...)`: `x || y || ...`
- `sand(x, y, ...)`: `x & y & ...`, s: **s**ingle char
- `sor(x, y, ...)`: `x | y | ...`
- `not(x)`: `!x`

### numeric literal

| Literal | True value |
| --- | --- |
| `0x15` | 21 |
| `0b1001` | 9 |
| `0o7622` | 3986 |
| `0x6.45` | 22.26953125 |
| `0b110001.1101` | 49.8125 |
| `0o25.74` | 21.9375 |