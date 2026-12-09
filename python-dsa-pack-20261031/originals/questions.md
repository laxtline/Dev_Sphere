# Original Python and DSA question bank

All exercises in this file are newly authored, independent practice material. CC0-1.0.

Return results from solve; no interactive input is needed. JSON null corresponds to Python None.


## 01 Python basics


### PYDSA-001 · Receipt total

Given nonnegative integer item prices and a nonnegative delivery fee, return the total bill.

Signature: `solve(prices, delivery)`

Examples:
```json
[
  {
    "args": [
      [
        12,
        7,
        9
      ],
      5
    ],
    "expected": 33
  },
  {
    "args": [
      [],
      0
    ],
    "expected": 0
  }
]
```

Hint: Accumulate prices, then add the fee.

Reference complexity: O(n) time, O(1) auxiliary space


### PYDSA-002 · Temperature label

Classify an integer Celsius reading: below 0 is frozen, 0 through 29 is mild, and 30 or above is hot. Return the lowercase label.

Signature: `solve(celsius)`

Examples:
```json
[
  {
    "args": [
      -3
    ],
    "expected": "frozen"
  },
  {
    "args": [
      0
    ],
    "expected": "mild"
  }
]
```

Hint: Check boundaries in increasing order.

Reference complexity: O(1) time and space


### PYDSA-003 · Age-based ticket

A ticket costs 0 for ages below 6, 40 for ages 6 through 17, and 90 for ages 18 and above. Given a nonnegative integer age, return the cost.

Signature: `solve(age)`

Examples:
```json
[
  {
    "args": [
      5
    ],
    "expected": 0
  },
  {
    "args": [
      6
    ],
    "expected": 40
  }
]
```

Hint: Use two thresholds.

Reference complexity: O(1) time and space


### PYDSA-004 · Sum even integers in a range

Given integers low <= high, return the sum of all even integers in the inclusive interval. Negative integers are allowed.

Signature: `solve(low, high)`

Examples:
```json
[
  {
    "args": [
      3,
      9
    ],
    "expected": 18
  },
  {
    "args": [
      -5,
      3
    ],
    "expected": -4
  }
]
```

Hint: Locate the first even number and use an arithmetic series.

Reference complexity: O(1) arithmetic operations, O(1) space


### PYDSA-005 · Countdown list

Given n >= 0, return the integers from n down to 0, including both ends.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      4
    ],
    "expected": [
      4,
      3,
      2,
      1,
      0
    ]
  },
  {
    "args": [
      0
    ],
    "expected": [
      0
    ]
  }
]
```

Hint: Use a negative step.

Reference complexity: O(n) time and output space


### PYDSA-006 · Multiplication row

Given integer value and nonnegative count, return the first count positive multiples of value, starting with value * 1.

Signature: `solve(value, count)`

Examples:
```json
[
  {
    "args": [
      7,
      4
    ],
    "expected": [
      7,
      14,
      21,
      28
    ]
  },
  {
    "args": [
      -2,
      3
    ],
    "expected": [
      -2,
      -4,
      -6
    ]
  }
]
```

Hint: Generate indices beginning at one.

Reference complexity: O(count) time and output space


### PYDSA-007 · Split elapsed seconds

Given nonnegative total seconds, return [hours, minutes, seconds]. Hours may exceed 23; minutes and seconds must be below 60.

Signature: `solve(total)`

Examples:
```json
[
  {
    "args": [
      3674
    ],
    "expected": [
      1,
      1,
      14
    ]
  },
  {
    "args": [
      0
    ],
    "expected": [
      0,
      0,
      0
    ]
  }
]
```

Hint: Apply divmod twice.

Reference complexity: O(1) arithmetic operations and space


### PYDSA-008 · Running balances

Given a starting integer balance and signed transaction amounts, return the balance after every transaction. Return [] when there are no transactions.

Signature: `solve(start, transactions)`

Examples:
```json
[
  {
    "args": [
      20,
      [
        5,
        -8,
        2
      ]
    ],
    "expected": [
      25,
      17,
      19
    ]
  },
  {
    "args": [
      0,
      []
    ],
    "expected": []
  }
]
```

Hint: Carry the current balance through the loop.

Reference complexity: O(n) time and output space


### PYDSA-009 · Gregorian leap year

Given a positive Gregorian calendar year, return whether it is a leap year.

Signature: `solve(year)`

Examples:
```json
[
  {
    "args": [
      2400
    ],
    "expected": true
  },
  {
    "args": [
      2100
    ],
    "expected": false
  }
]
```

Hint: Century years need a divisibility check by 400.

Reference complexity: O(1) arithmetic operations and space


### PYDSA-010 · Checkerboard cell

A board uses zero-based row and column coordinates. Cell (0,0) is light and each horizontal or vertical neighbor has the other color. Return light or dark for a nonnegative coordinate.

Signature: `solve(row, column)`

Examples:
```json
[
  {
    "args": [
      0,
      0
    ],
    "expected": "light"
  },
  {
    "args": [
      2,
      3
    ],
    "expected": "dark"
  }
]
```

Hint: The parity of the coordinate sum determines the color.

Reference complexity: O(1) time and space


## 02 Number algorithms


### PYDSA-011 · Decimal digit sum

Return the sum of the decimal digits of abs(n), for any integer n.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      -507
    ],
    "expected": 12
  },
  {
    "args": [
      0
    ],
    "expected": 0
  }
]
```

Hint: Repeatedly divide by ten.

Reference complexity: O(d) time and O(1) auxiliary integer variables; d is digit count


### PYDSA-012 · Reverse decimal digits

Reverse the decimal digits of abs(n), drop resulting leading zeroes, and restore the original sign. Return an integer.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      -3040
    ],
    "expected": -403
  },
  {
    "args": [
      0
    ],
    "expected": 0
  }
]
```

Hint: Build a number from the rightmost digits.

Reference complexity: O(d) arithmetic operations, O(1) integer variables


### PYDSA-013 · Greatest common divisor

Return the nonnegative greatest common divisor of integers a and b. Define gcd(0,0) as 0.

Signature: `solve(a, b)`

Examples:
```json
[
  {
    "args": [
      54,
      24
    ],
    "expected": 6
  },
  {
    "args": [
      -18,
      12
    ],
    "expected": 6
  }
]
```

Hint: Use the Euclidean remainder recurrence.

Reference complexity: O(log(min(abs(a),abs(b))+1)) iterations, O(1) integer variables


### PYDSA-014 · Least common multiple

Return the nonnegative least common multiple of integers a and b. Return 0 if either input is 0.

Signature: `solve(a, b)`

Examples:
```json
[
  {
    "args": [
      12,
      18
    ],
    "expected": 36
  },
  {
    "args": [
      -6,
      15
    ],
    "expected": 30
  }
]
```

Hint: Divide by gcd before multiplying.

Reference complexity: O(log(min(abs(a),abs(b))+1)) gcd iterations


### PYDSA-015 · Primality check

Given an integer n, return True exactly when n is a prime number.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      29
    ],
    "expected": true
  },
  {
    "args": [
      49
    ],
    "expected": false
  }
]
```

Hint: A composite number has a factor at most its square root.

Reference complexity: O(sqrt(n)) time for n>=2, O(1) space


### PYDSA-016 · Primes through a limit

Given n >= 0, return all prime integers <= n in ascending order.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      16
    ],
    "expected": [
      2,
      3,
      5,
      7,
      11,
      13
    ]
  },
  {
    "args": [
      0
    ],
    "expected": []
  }
]
```

Hint: Cross out multiples beginning with p squared.

Reference complexity: O(n log log n) time, O(n) space


### PYDSA-017 · Iterative factorial

Given n >= 0, return n factorial. Use iteration rather than recursion.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      0
    ],
    "expected": 1
  },
  {
    "args": [
      6
    ],
    "expected": 720
  }
]
```

Hint: Begin with the multiplicative identity.

Reference complexity: O(n) multiplications; big-integer output grows with n


### PYDSA-018 · Integer exponentiation

Given integer base and exponent >= 0, return base ** exponent using repeated squaring. Define exponent zero to give 1, including base zero.

Signature: `solve(base, exponent)`

Examples:
```json
[
  {
    "args": [
      3,
      7
    ],
    "expected": 2187
  },
  {
    "args": [
      -2,
      5
    ],
    "expected": -32
  }
]
```

Hint: Read the exponent one binary digit at a time.

Reference complexity: O(log(exponent+1)) big-integer multiplications


### PYDSA-019 · Base conversion

Given n >= 0 and base between 2 and 16 inclusive, return n in that base using uppercase letters A through F.

Signature: `solve(n, base)`

Examples:
```json
[
  {
    "args": [
      45,
      2
    ],
    "expected": "101101"
  },
  {
    "args": [
      255,
      16
    ],
    "expected": "FF"
  }
]
```

Hint: Remainders arrive in reverse output order.

Reference complexity: O(log_base(n+1)) time and output space


### PYDSA-020 · Prime factor list

Given n >= 2, return its prime factors in ascending order, retaining repetitions.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      84
    ],
    "expected": [
      2,
      2,
      3,
      7
    ]
  },
  {
    "args": [
      17
    ],
    "expected": [
      17
    ]
  }
]
```

Hint: Fully remove each candidate factor before advancing.

Reference complexity: O(sqrt(n)) trial divisions, O(log n) output space


## 03 Strings


### PYDSA-021 · Reverse word order

Split text on any whitespace and return its words in reverse order joined by single spaces. Empty or whitespace-only input returns an empty string.

Signature: `solve(text)`

Examples:
```json
[
  {
    "args": [
      "  red\tgreen blue  "
    ],
    "expected": "blue green red"
  },
  {
    "args": [
      ""
    ],
    "expected": ""
  }
]
```

Hint: Use split without a separator to normalize whitespace.

Reference complexity: O(n) time and space


### PYDSA-022 · ASCII phrase palindrome

Input contains ASCII characters. Ignore everything except ASCII letters and digits, compare case-insensitively, and return whether the remaining sequence is a palindrome. An empty sequence is a palindrome.

Signature: `solve(text)`

Examples:
```json
[
  {
    "args": [
      "Never odd, or even!"
    ],
    "expected": true
  },
  {
    "args": [
      "robot"
    ],
    "expected": false
  }
]
```

Hint: Normalize first, then compare both directions.

Reference complexity: O(n) time and space


### PYDSA-023 · Run length encoding

Given a string, return a list of [character, count] pairs for consecutive equal-character runs. Return [] for an empty string.

Signature: `solve(text)`

Examples:
```json
[
  {
    "args": [
      "wwaaa!"
    ],
    "expected": [
      [
        "w",
        2
      ],
      [
        "a",
        3
      ],
      [
        "!",
        1
      ]
    ]
  },
  {
    "args": [
      ""
    ],
    "expected": []
  }
]
```

Hint: Only the latest run can be extended.

Reference complexity: O(n) time, O(n) output space


### PYDSA-024 · Case-sensitive anagrams

Return whether two strings contain the same characters with the same multiplicities. Spaces and letter case are significant.

Signature: `solve(first, second)`

Examples:
```json
[
  {
    "args": [
      "aabc",
      "caba"
    ],
    "expected": true
  },
  {
    "args": [
      "Ab",
      "ab"
    ],
    "expected": false
  }
]
```

Hint: Compare character counts.

Reference complexity: O(n+m) time, O(k) space for distinct characters


### PYDSA-025 · First unique character index

Return the zero-based index of the first character that occurs exactly once in text, or -1 if none exists.

Signature: `solve(text)`

Examples:
```json
[
  {
    "args": [
      "swiss"
    ],
    "expected": 1
  },
  {
    "args": [
      "aabb"
    ],
    "expected": -1
  }
]
```

Hint: Count first and scan in original order.

Reference complexity: O(n) time, O(k) space


### PYDSA-026 · Rotate text right

Rotate text right by k positions, where k is any integer. Negative k rotates left. Empty text remains empty.

Signature: `solve(text, k)`

Examples:
```json
[
  {
    "args": [
      "planet",
      2
    ],
    "expected": "etplan"
  },
  {
    "args": [
      "abcd",
      -1
    ],
    "expected": "bcda"
  }
]
```

Hint: Reduce the shift modulo the length.

Reference complexity: O(n) time and output space


### PYDSA-027 · Common prefix

Given a list of strings, return their longest shared prefix. Return an empty string for an empty list.

Signature: `solve(words)`

Examples:
```json
[
  {
    "args": [
      [
        "stone",
        "stove",
        "stop"
      ]
    ],
    "expected": "sto"
  },
  {
    "args": [
      []
    ],
    "expected": ""
  }
]
```

Hint: A prefix can only shrink as new words arrive.

Reference complexity: O(total input characters) time, O(length of first word) temporary space


### PYDSA-028 · All overlapping matches

Given text and a nonempty pattern, return every zero-based start index where the pattern occurs, allowing overlaps.

Signature: `solve(text, pattern)`

Examples:
```json
[
  {
    "args": [
      "ababa",
      "aba"
    ],
    "expected": [
      0,
      2
    ]
  },
  {
    "args": [
      "aaaa",
      "aa"
    ],
    "expected": [
      0,
      1,
      2
    ]
  }
]
```

Hint: Try every possible starting position.

Reference complexity: O(n*m) time, O(n) output space


### PYDSA-029 · ASCII Caesar shift

Shift every ASCII English letter by k positions modulo 26, preserving letter case. Leave other characters unchanged; k may be negative.

Signature: `solve(text, k)`

Examples:
```json
[
  {
    "args": [
      "Az-z!",
      2
    ],
    "expected": "Cb-b!"
  },
  {
    "args": [
      "abc",
      -1
    ],
    "expected": "zab"
  }
]
```

Hint: Use separate origins for uppercase and lowercase letters.

Reference complexity: O(n) time and output space


### PYDSA-030 · Longest distinct-character window

Return the length of the longest contiguous substring containing no repeated character.

Signature: `solve(text)`

Examples:
```json
[
  {
    "args": [
      "abcaefb"
    ],
    "expected": 5
  },
  {
    "args": [
      "aaaa"
    ],
    "expected": 1
  }
]
```

Hint: Move the left edge past a repeated character without moving it backward.

Reference complexity: O(n) expected time, O(k) space


## 04 Lists and matrices


### PYDSA-031 · Keep first occurrences

Given a list of integers, remove duplicates while preserving the order of each value's first appearance.

Signature: `solve(values)`

Examples:
```json
[
  {
    "args": [
      [
        4,
        2,
        4,
        1,
        2
      ]
    ],
    "expected": [
      4,
      2,
      1
    ]
  },
  {
    "args": [
      []
    ],
    "expected": []
  }
]
```

Hint: Track which values have already appeared.

Reference complexity: O(n) expected time, O(n) space


### PYDSA-032 · Second distinct largest

Return the second-largest distinct integer in values, or None when fewer than two distinct values exist.

Signature: `solve(values)`

Examples:
```json
[
  {
    "args": [
      [
        8,
        8,
        3,
        6
      ]
    ],
    "expected": 6
  },
  {
    "args": [
      [
        5,
        5
      ]
    ],
    "expected": null
  }
]
```

Hint: Maintain the two largest distinct values.

Reference complexity: O(n) time and O(1) auxiliary space


### PYDSA-033 · Stable zero relocation

Return a new list with every zero moved to the end and the order of all nonzero integers preserved.

Signature: `solve(values)`

Examples:
```json
[
  {
    "args": [
      [
        0,
        5,
        0,
        -2,
        3
      ]
    ],
    "expected": [
      5,
      -2,
      3,
      0,
      0
    ]
  },
  {
    "args": [
      []
    ],
    "expected": []
  }
]
```

Hint: Collect the nonzero values and count the remaining slots.

Reference complexity: O(n) time and output space


### PYDSA-034 · Inclusive range totals

Given integer values and valid inclusive index pairs [left,right], return one sum per query. With no queries return [].

Signature: `solve(values, queries)`

Examples:
```json
[
  {
    "args": [
      [
        2,
        -3,
        5,
        4
      ],
      [
        [
          0,
          2
        ],
        [
          2,
          3
        ],
        [
          1,
          1
        ]
      ]
    ],
    "expected": [
      4,
      9,
      -3
    ]
  },
  {
    "args": [
      [],
      []
    ],
    "expected": []
  }
]
```

Hint: A zero-prefixed cumulative sum handles the left boundary cleanly.

Reference complexity: O(n+q) time, O(n+q) space


### PYDSA-035 · Rectangular matrix transpose

Given a nonempty rectangular matrix whose rows are nonempty, return its transpose. Also accept [] and return [].

Signature: `solve(matrix)`

Examples:
```json
[
  {
    "args": [
      [
        [
          1,
          2,
          3
        ],
        [
          4,
          5,
          6
        ]
      ]
    ],
    "expected": [
      [
        1,
        4
      ],
      [
        2,
        5
      ],
      [
        3,
        6
      ]
    ]
  },
  {
    "args": [
      []
    ],
    "expected": []
  }
]
```

Hint: Rows become columns.

Reference complexity: O(rows*columns) time and output space


### PYDSA-036 · Clockwise matrix spiral

Given [] or a rectangular integer matrix with nonempty rows, return all entries in clockwise spiral order beginning at the top-left.

Signature: `solve(matrix)`

Examples:
```json
[
  {
    "args": [
      [
        [
          1,
          2,
          3
        ],
        [
          4,
          5,
          6
        ],
        [
          7,
          8,
          9
        ]
      ]
    ],
    "expected": [
      1,
      2,
      3,
      6,
      9,
      8,
      7,
      4,
      5
    ]
  },
  {
    "args": [
      [
        [
          1
        ],
        [
          2
        ],
        [
          3
        ]
      ]
    ],
    "expected": [
      1,
      2,
      3
    ]
  }
]
```

Hint: Shrink four boundaries and guard against revisiting a final row or column.

Reference complexity: O(rows*columns) time and output space


### PYDSA-037 · Merge touching intervals

Given closed intervals [start,end] with start <= end, merge overlapping or endpoint-touching intervals. Return intervals sorted by start.

Signature: `solve(intervals)`

Examples:
```json
[
  {
    "args": [
      [
        [
          5,
          8
        ],
        [
          1,
          3
        ],
        [
          3,
          6
        ],
        [
          10,
          11
        ]
      ]
    ],
    "expected": [
      [
        1,
        8
      ],
      [
        10,
        11
      ]
    ]
  },
  {
    "args": [
      []
    ],
    "expected": []
  }
]
```

Hint: Sort starts, then extend the current merged endpoint.

Reference complexity: O(n log n) time, O(n) space


### PYDSA-038 · Products excluding each position

Return a list where each position equals the product of all input values except that position. Do not use division. For a one-element list return [1]; [] returns [].

Signature: `solve(values)`

Examples:
```json
[
  {
    "args": [
      [
        2,
        3,
        4
      ]
    ],
    "expected": [
      12,
      8,
      6
    ]
  },
  {
    "args": [
      [
        0,
        3,
        0
      ]
    ],
    "expected": [
      0,
      0,
      0
    ]
  }
]
```

Hint: Combine the product to the left with the product to the right.

Reference complexity: O(n) arithmetic operations, O(n) output and O(1) auxiliary variables


### PYDSA-039 · Maximum nonempty subarray sum

Given a nonempty integer list, return the largest sum of any nonempty contiguous subarray.

Signature: `solve(values)`

Examples:
```json
[
  {
    "args": [
      [
        -3,
        4,
        -1,
        5,
        -8
      ]
    ],
    "expected": 8
  },
  {
    "args": [
      [
        -5,
        -2,
        -9
      ]
    ],
    "expected": -2
  }
]
```

Hint: At each value, either extend the previous segment or start a new one.

Reference complexity: O(n) time; this slice-based version uses O(n) temporary space


### PYDSA-040 · Maximum in each fixed window

Given integers values and 1 <= k <= len(values), return the maximum of each contiguous length-k window.

Signature: `solve(values, k)`

Examples:
```json
[
  {
    "args": [
      [
        4,
        1,
        3,
        5,
        2
      ],
      3
    ],
    "expected": [
      4,
      5,
      5
    ]
  },
  {
    "args": [
      [
        2,
        2
      ],
      1
    ],
    "expected": [
      2,
      2
    ]
  }
]
```

Hint: Store useful candidate indices in decreasing value order.

Reference complexity: O(n) time, O(k) auxiliary space plus output


## 05 Dictionaries and sets


### PYDSA-041 · Whitespace word counts

Split text on whitespace and return a dictionary mapping each case-sensitive word to its occurrence count. Punctuation stays attached to a word.

Signature: `solve(text)`

Examples:
```json
[
  {
    "args": [
      "tea tea coffee"
    ],
    "expected": {
      "tea": 2,
      "coffee": 1
    }
  },
  {
    "args": [
      ""
    ],
    "expected": {}
  }
]
```

Hint: Use words as keys.

Reference complexity: O(n) time, O(n) space in the worst case


### PYDSA-042 · Group keys by value

Given a dictionary whose values are strings, return a dictionary mapping each value to the sorted list of original keys. Original keys are strings.

Signature: `solve(mapping)`

Examples:
```json
[
  {
    "args": [
      {
        "b": "x",
        "a": "x",
        "c": "y"
      }
    ],
    "expected": {
      "x": [
        "a",
        "b"
      ],
      "y": [
        "c"
      ]
    }
  },
  {
    "args": [
      {}
    ],
    "expected": {}
  }
]
```

Hint: A value may correspond to several keys.

Reference complexity: O(n log n) time worst case, O(n) space


### PYDSA-043 · Combine inventory counts

Given two dictionaries of string-to-integer counts, return their key union with counts added. Preserve keys whose resulting count is zero.

Signature: `solve(first, second)`

Examples:
```json
[
  {
    "args": [
      {
        "a": 4,
        "b": 1
      },
      {
        "a": -4,
        "c": 2
      }
    ],
    "expected": {
      "a": 0,
      "b": 1,
      "c": 2
    }
  },
  {
    "args": [
      {},
      {}
    ],
    "expected": {}
  }
]
```

Hint: Start from a copy so input dictionaries stay unchanged.

Reference complexity: O(n+m) expected time and space


### PYDSA-044 · Set operation report

Given integer lists a and b, return a dictionary with sorted unique values for union, intersection, and only_a.

Signature: `solve(a, b)`

Examples:
```json
[
  {
    "args": [
      [
        3,
        1,
        3
      ],
      [
        2,
        3
      ]
    ],
    "expected": {
      "union": [
        1,
        2,
        3
      ],
      "intersection": [
        3
      ],
      "only_a": [
        1
      ]
    }
  },
  {
    "args": [
      [],
      []
    ],
    "expected": {
      "union": [],
      "intersection": [],
      "only_a": []
    }
  }
]
```

Hint: Convert inputs to sets before computing each operation.

Reference complexity: O((n+m) log(n+m)) time, O(n+m) space


### PYDSA-045 · Pair with a target sum

Scan values from left to right. Return [i,j] for the first index j that has a previous complement summing to target; use the earliest such i. If none exists, return [].

Signature: `solve(values, target)`

Examples:
```json
[
  {
    "args": [
      [
        8,
        3,
        6,
        5
      ],
      11
    ],
    "expected": [
      0,
      1
    ]
  },
  {
    "args": [
      [
        4,
        4
      ],
      8
    ],
    "expected": [
      0,
      1
    ]
  }
]
```

Hint: Check for the complement before inserting the current value.

Reference complexity: O(n) expected time and space


### PYDSA-046 · Group character-equivalent words

Given words, group words having identical case-sensitive character counts. Preserve input order inside each group and order groups by their first encountered word.

Signature: `solve(words)`

Examples:
```json
[
  {
    "args": [
      [
        "arc",
        "cat",
        "car",
        "act",
        "dog"
      ]
    ],
    "expected": [
      [
        "arc",
        "car"
      ],
      [
        "cat",
        "act"
      ],
      [
        "dog"
      ]
    ]
  },
  {
    "args": [
      []
    ],
    "expected": []
  }
]
```

Hint: Use a canonical character order as a grouping key.

Reference complexity: O(sum(L log L)) time and O(total characters) space


### PYDSA-047 · Most frequent values

Return at most k distinct integers ordered by descending frequency, breaking ties by ascending numeric value. Assume k >= 0.

Signature: `solve(values, k)`

Examples:
```json
[
  {
    "args": [
      [
        5,
        2,
        5,
        2,
        7
      ],
      2
    ],
    "expected": [
      2,
      5
    ]
  },
  {
    "args": [
      [
        9
      ],
      0
    ],
    "expected": []
  }
]
```

Hint: Sort keys using both ranking criteria.

Reference complexity: O(n+u log u) time, O(u) space


### PYDSA-048 · Longest consecutive-value run

Given unsorted integers, return the length of the longest run of consecutive distinct integer values. Duplicate values do not extend a run.

Signature: `solve(values)`

Examples:
```json
[
  {
    "args": [
      [
        8,
        3,
        5,
        4,
        4,
        10
      ]
    ],
    "expected": 3
  },
  {
    "args": [
      []
    ],
    "expected": 0
  }
]
```

Hint: Only begin a walk at a value with no predecessor.

Reference complexity: O(n) expected time and space


### PYDSA-049 · Count subarrays with a target sum

Return how many nonempty contiguous subarrays of values sum to target. Negative numbers and zeroes are allowed.

Signature: `solve(values, target)`

Examples:
```json
[
  {
    "args": [
      [
        2,
        -1,
        2
      ],
      3
    ],
    "expected": 1
  },
  {
    "args": [
      [
        0,
        0
      ],
      0
    ],
    "expected": 3
  }
]
```

Hint: Count earlier prefix sums differing from the current prefix by target.

Reference complexity: O(n) expected time and space


### PYDSA-050 · First value repeated during a scan

Return the first integer encountered for a second time when scanning left to right, or None when all values are distinct.

Signature: `solve(values)`

Examples:
```json
[
  {
    "args": [
      [
        5,
        8,
        3,
        8,
        5
      ]
    ],
    "expected": 8
  },
  {
    "args": [
      [
        1,
        2
      ]
    ],
    "expected": null
  }
]
```

Hint: Stop when a value is already in the seen set.

Reference complexity: O(n) expected time and space


## 06 Python language practice


### PYDSA-051 · Parse integer text safely

Given a list of strings, apply Python int(text) to each. Return the parsed integer or None when conversion raises ValueError.

Signature: `solve(texts)`

Examples:
```json
[
  {
    "args": [
      [
        " 12 ",
        "x",
        "-7",
        "3.2"
      ]
    ],
    "expected": [
      12,
      null,
      -7,
      null
    ]
  },
  {
    "args": [
      []
    ],
    "expected": []
  }
]
```

Hint: Catch only the expected conversion exception.

Reference complexity: O(total input characters) time, O(n) output space


### PYDSA-052 · Squares from a generator

Create an inner generator yielding i*i for i in range(n), then return its yielded values as a list. Assume n >= 0.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      5
    ],
    "expected": [
      0,
      1,
      4,
      9,
      16
    ]
  },
  {
    "args": [
      0
    ],
    "expected": []
  }
]
```

Hint: Use yield inside an inner function.

Reference complexity: O(n) time and output space


### PYDSA-053 · A closure accumulator

Use an inner function and nonlocal state to accumulate signed deltas starting at initial. Return each updated total.

Signature: `solve(initial, deltas)`

Examples:
```json
[
  {
    "args": [
      10,
      [
        3,
        -4,
        2
      ]
    ],
    "expected": [
      13,
      9,
      11
    ]
  },
  {
    "args": [
      5,
      []
    ],
    "expected": []
  }
]
```

Hint: nonlocal lets an inner function modify an enclosing binding.

Reference complexity: O(n) time and output space


### PYDSA-054 · Count decorated calls

Create a decorator that increments a local counter whenever its wrapped function is called. Wrap a squaring function, call it for every value, and return {results: [...], calls: n}.

Signature: `solve(values)`

Examples:
```json
[
  {
    "args": [
      [
        2,
        -3
      ]
    ],
    "expected": {
      "results": [
        4,
        9
      ],
      "calls": 2
    }
  },
  {
    "args": [
      []
    ],
    "expected": {
      "results": [],
      "calls": 0
    }
  }
]
```

Hint: Keep counting state in the enclosing scope.

Reference complexity: O(n) time and output space


### PYDSA-055 · Account class exercise

Implement an inner Account class starting at balance 0. For each [operation, amount], deposit adds a nonnegative amount; withdraw subtracts it only if funds suffice. Return {balance: final, accepted: list of booleans}. Operations are deposit or withdraw.

Signature: `solve(operations)`

Examples:
```json
[
  {
    "args": [
      [
        [
          "deposit",
          12
        ],
        [
          "withdraw",
          5
        ],
        [
          "withdraw",
          10
        ]
      ]
    ],
    "expected": {
      "balance": 7,
      "accepted": [
        true,
        true,
        false
      ]
    }
  },
  {
    "args": [
      []
    ],
    "expected": {
      "balance": 0,
      "accepted": []
    }
  }
]
```

Hint: Store balance on the instance and check before subtracting.

Reference complexity: O(n) time and output space


### PYDSA-056 · Read JSON order totals

Given a valid JSON array of objects with integer quantity and integer price fields, parse it and return the sum of quantity*price. Counts and prices are nonnegative.

Signature: `solve(text)`

Examples:
```json
[
  {
    "args": [
      "[{\"quantity\":3,\"price\":7},{\"quantity\":2,\"price\":4}]"
    ],
    "expected": 29
  },
  {
    "args": [
      "[]"
    ],
    "expected": 0
  }
]
```

Hint: Parse once and compute each row subtotal.

Reference complexity: O(input length) time and space


### PYDSA-057 · Read a CSV score column

Given valid CSV text with a header containing score, return the sum of the integer score field across all data rows. Use the csv module so quoted commas are handled.

Signature: `solve(text)`

Examples:
```json
[
  {
    "args": [
      "name,score\n\"Rao, A\",8\nMina,11\n"
    ],
    "expected": 19
  },
  {
    "args": [
      "name,score\n"
    ],
    "expected": 0
  }
]
```

Hint: DictReader exposes fields by their header names.

Reference complexity: O(input length) time and space


### PYDSA-058 · Calendar day difference

Given two valid ISO dates YYYY-MM-DD, return signed days from first to second using the datetime standard library.

Signature: `solve(first, second)`

Examples:
```json
[
  {
    "args": [
      "2028-02-28",
      "2028-03-01"
    ],
    "expected": 2
  },
  {
    "args": [
      "2026-11-03",
      "2026-11-01"
    ],
    "expected": -2
  }
]
```

Hint: Subtract date objects instead of estimating month lengths.

Reference complexity: O(1) time and space for fixed-size date inputs


### PYDSA-059 · Find signed ASCII integers

Return all signed or unsigned ASCII integer substrings found left to right. A sign immediately before a digit belongs to that integer. Use a regular expression; decimal points simply separate matches.

Signature: `solve(text)`

Examples:
```json
[
  {
    "args": [
      "x=-12 y=+7 z=003"
    ],
    "expected": [
      -12,
      7,
      3
    ]
  },
  {
    "args": [
      "3.5"
    ],
    "expected": [
      3,
      5
    ]
  }
]
```

Hint: A sign is optional; at least one ASCII digit is required.

Reference complexity: O(n) time and output space


### PYDSA-060 · Sort records with a key

Given objects containing name and integer score, return them in descending score order, preserving original order for equal scores.

Signature: `solve(records)`

Examples:
```json
[
  {
    "args": [
      [
        {
          "name": "N",
          "score": 7
        },
        {
          "name": "M",
          "score": 9
        },
        {
          "name": "P",
          "score": 7
        }
      ]
    ],
    "expected": [
      {
        "name": "M",
        "score": 9
      },
      {
        "name": "N",
        "score": 7
      },
      {
        "name": "P",
        "score": 7
      }
    ]
  },
  {
    "args": [
      []
    ],
    "expected": []
  }
]
```

Hint: Python sorting is stable.

Reference complexity: O(n log n) time, O(n) space


## 07 Searching and sorting


### PYDSA-061 · First position not below target

Given sorted nondecreasing integers and a target, return the first index whose value is >= target, or len(values) if no such index exists. Use binary search.

Signature: `solve(values, target)`

Examples:
```json
[
  {
    "args": [
      [
        1,
        3,
        3,
        8
      ],
      3
    ],
    "expected": 1
  },
  {
    "args": [
      [
        1,
        3
      ],
      4
    ],
    "expected": 2
  }
]
```

Hint: Keep a half-open search interval.

Reference complexity: O(log(n+1)) time, O(1) space


### PYDSA-062 · First and last target positions

Given a sorted nondecreasing list, return [first,last] for target. Return [-1,-1] when target is absent.

Signature: `solve(values, target)`

Examples:
```json
[
  {
    "args": [
      [
        1,
        4,
        4,
        4,
        9
      ],
      4
    ],
    "expected": [
      1,
      3
    ]
  },
  {
    "args": [
      [
        1,
        2
      ],
      3
    ],
    "expected": [
      -1,
      -1
    ]
  }
]
```

Hint: Find both insertion boundaries.

Reference complexity: O(log(n+1)) time, O(1) space


### PYDSA-063 · Floor square root

Given n >= 0, return the largest integer r satisfying r*r <= n. Use binary search without floating point.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      35
    ],
    "expected": 5
  },
  {
    "args": [
      36
    ],
    "expected": 6
  }
]
```

Hint: Maintain a feasible low and an infeasible high.

Reference complexity: O(log(n+1)) big-integer comparisons and multiplications


### PYDSA-064 · Search a rotated unique list

An ascending list of distinct integers was cyclically rotated any number of positions. Return the index of target or -1. [] is allowed.

Signature: `solve(values, target)`

Examples:
```json
[
  {
    "args": [
      [
        7,
        9,
        1,
        3,
        5
      ],
      3
    ],
    "expected": 3
  },
  {
    "args": [
      [
        3
      ],
      2
    ],
    "expected": -1
  }
]
```

Hint: At least one half of a unique rotated interval is sorted.

Reference complexity: O(log(n+1)) time, O(1) space


### PYDSA-065 · Insertion sort

Return the integers sorted ascending using insertion sort; leave the input list unchanged.

Signature: `solve(values)`

Examples:
```json
[
  {
    "args": [
      [
        5,
        -1,
        5,
        2
      ]
    ],
    "expected": [
      -1,
      2,
      5,
      5
    ]
  },
  {
    "args": [
      []
    ],
    "expected": []
  }
]
```

Hint: Insert the next value into the sorted prefix.

Reference complexity: O(n^2) worst-case time, O(n) copied output


### PYDSA-066 · Merge sort

Return a sorted copy of integer values using recursive merge sort.

Signature: `solve(values)`

Examples:
```json
[
  {
    "args": [
      [
        6,
        1,
        4,
        1
      ]
    ],
    "expected": [
      1,
      1,
      4,
      6
    ]
  },
  {
    "args": [
      []
    ],
    "expected": []
  }
]
```

Hint: Sort halves, then merge with two pointers.

Reference complexity: O(n log n) time, O(n) peak auxiliary space


### PYDSA-067 · Three-way sign partition

Return a list containing all negatives, then zeroes, then positives, preserving the original order within each group.

Signature: `solve(values)`

Examples:
```json
[
  {
    "args": [
      [
        3,
        -1,
        0,
        -4,
        2,
        0
      ]
    ],
    "expected": [
      -1,
      -4,
      0,
      0,
      3,
      2
    ]
  },
  {
    "args": [
      []
    ],
    "expected": []
  }
]
```

Hint: Use stable filters for the three categories.

Reference complexity: O(n) time and output space


### PYDSA-068 · K-th smallest with a heap

Given 1 <= k <= len(values), return the k-th smallest integer counting duplicates. Use a heap of at most k elements.

Signature: `solve(values, k)`

Examples:
```json
[
  {
    "args": [
      [
        8,
        2,
        2,
        5
      ],
      3
    ],
    "expected": 5
  },
  {
    "args": [
      [
        7
      ],
      1
    ],
    "expected": 7
  }
]
```

Hint: A size-k max-heap retains the k smallest values seen.

Reference complexity: O(n log(k+1)) time, O(k) space


### PYDSA-069 · Closest sorted pair distance

Given at least two integers, return the minimum absolute difference between any two values, including duplicates.

Signature: `solve(values)`

Examples:
```json
[
  {
    "args": [
      [
        14,
        3,
        9,
        10
      ]
    ],
    "expected": 1
  },
  {
    "args": [
      [
        4,
        4
      ]
    ],
    "expected": 0
  }
]
```

Hint: A closest pair is adjacent after sorting.

Reference complexity: O(n log n) time, O(n) space


### PYDSA-070 · Smallest ordered shipping capacity

Given positive package weights and days >= 1, find the smallest integer capacity that ships all packages in order using at most days days. A day ships a contiguous group; [] requires capacity 0.

Signature: `solve(weights, days)`

Examples:
```json
[
  {
    "args": [
      [
        3,
        2,
        4,
        1
      ],
      2
    ],
    "expected": 5
  },
  {
    "args": [
      [
        5,
        1
      ],
      5
    ],
    "expected": 5
  }
]
```

Hint: Feasibility changes monotonically as capacity increases.

Reference complexity: O(n log(sum(weights)+1)) time, O(1) auxiliary space


## 08 Stacks queues and linked lists


### PYDSA-071 · Balanced bracket text

Given text containing only ()[]{}, return whether all brackets close in the correct nesting order. Empty text is balanced.

Signature: `solve(text)`

Examples:
```json
[
  {
    "args": [
      "{[()]}"
    ],
    "expected": true
  },
  {
    "args": [
      "([)]"
    ],
    "expected": false
  }
]
```

Hint: The next closer must match the most recent opener.

Reference complexity: O(n) time and space


### PYDSA-072 · Next strictly greater value

For each integer, return the first strictly greater value to its right, or None if absent.

Signature: `solve(values)`

Examples:
```json
[
  {
    "args": [
      [
        3,
        1,
        3,
        4
      ]
    ],
    "expected": [
      4,
      3,
      4,
      null
    ]
  },
  {
    "args": [
      [
        2,
        2
      ]
    ],
    "expected": [
      null,
      null
    ]
  }
]
```

Hint: Keep unresolved indices on a decreasing stack.

Reference complexity: O(n) time and space


### PYDSA-073 · Postfix integer calculation

Evaluate valid postfix tokens using integer +, -, and *. Tokens form one expression; negative integer literals are allowed. Return its value.

Signature: `solve(tokens)`

Examples:
```json
[
  {
    "args": [
      [
        "6",
        "2",
        "-",
        "3",
        "*"
      ]
    ],
    "expected": 12
  },
  {
    "args": [
      [
        "-5",
        "2",
        "+"
      ]
    ],
    "expected": -3
  }
]
```

Hint: Pop right operand before left operand.

Reference complexity: O(n) stack operations, O(n) space


### PYDSA-074 · Queue using two stacks

Process [push,value] and [pop] operations on a FIFO queue implemented with two stacks. Return every popped value; popping an empty queue yields None.

Signature: `solve(operations)`

Examples:
```json
[
  {
    "args": [
      [
        [
          "push",
          3
        ],
        [
          "push",
          8
        ],
        [
          "pop"
        ],
        [
          "push",
          2
        ],
        [
          "pop"
        ],
        [
          "pop"
        ],
        [
          "pop"
        ]
      ]
    ],
    "expected": [
      3,
      8,
      2,
      null
    ]
  },
  {
    "args": [
      []
    ],
    "expected": []
  }
]
```

Hint: Transfer only when the outgoing stack is empty.

Reference complexity: O(n) total time, O(n) space


### PYDSA-075 · Round-robin work schedule

Jobs are [name,positive duration] with unique string names. All arrive at time 0 in list order. Repeatedly run the front job for min(quantum, remaining), then requeue unfinished jobs. Return [name,completion_time] in completion order. quantum >= 1.

Signature: `solve(jobs, quantum)`

Examples:
```json
[
  {
    "args": [
      [
        [
          "A",
          4
        ],
        [
          "B",
          1
        ]
      ],
      2
    ],
    "expected": [
      [
        "B",
        3
      ],
      [
        "A",
        5
      ]
    ]
  },
  {
    "args": [
      [],
      3
    ],
    "expected": []
  }
]
```

Hint: A deque naturally moves unfinished jobs to the back.

Reference complexity: O(sum(ceil(duration/quantum))) time, O(number of jobs) space


### PYDSA-076 · Reverse a singly linked list

Build a singly linked list from values, reverse its next pointers iteratively, and return the reversed values as a list.

Signature: `solve(values)`

Examples:
```json
[
  {
    "args": [
      [
        2,
        5,
        9
      ]
    ],
    "expected": [
      9,
      5,
      2
    ]
  },
  {
    "args": [
      []
    ],
    "expected": []
  }
]
```

Hint: Save the next pointer before redirecting it.

Reference complexity: O(n) time, O(n) nodes and returned output


### PYDSA-077 · Second middle node

Build a singly linked list and find its middle using slow and fast pointers. For even lengths return the later middle value. [] returns None.

Signature: `solve(values)`

Examples:
```json
[
  {
    "args": [
      [
        7,
        8,
        9,
        10
      ]
    ],
    "expected": 9
  },
  {
    "args": [
      [
        1,
        2,
        3
      ]
    ],
    "expected": 2
  }
]
```

Hint: Move one pointer twice as quickly.

Reference complexity: O(n) time, O(n) allocated nodes


### PYDSA-078 · Remove an indexed linked node

Build a singly linked list and remove its zero-based index-th node by changing pointers. If index is negative or outside the list, leave it unchanged. Return remaining values.

Signature: `solve(values, index)`

Examples:
```json
[
  {
    "args": [
      [
        2,
        4,
        6
      ],
      0
    ],
    "expected": [
      4,
      6
    ]
  },
  {
    "args": [
      [
        2,
        4,
        6
      ],
      2
    ],
    "expected": [
      2,
      4
    ]
  }
]
```

Hint: A dummy node makes removal of the head a regular pointer update.

Reference complexity: O(n) time and allocated space


### PYDSA-079 · Find a linked-list cycle entry

Build one node per value. Link the final node to entry when 0 <= entry < len(values); otherwise leave it terminal. Use Floyd's algorithm to return the cycle entry index, or -1 if acyclic. Values may repeat.

Signature: `solve(values, entry)`

Examples:
```json
[
  {
    "args": [
      [
        8,
        8,
        2,
        5
      ],
      1
    ],
    "expected": 1
  },
  {
    "args": [
      [
        1
      ],
      0
    ],
    "expected": 0
  }
]
```

Hint: After a meeting, restart one pointer at the head and advance both by one.

Reference complexity: O(n) time and allocated nodes; O(1) extra detection state


### PYDSA-080 · Least-recently-used cache

Given nonnegative capacity, process [put,key,value] and [get,key]. Keys and values are integers. Return all get results, with None for misses. Successful get and put make a key most recent; evict the least recent when needed.

Signature: `solve(capacity, operations)`

Examples:
```json
[
  {
    "args": [
      2,
      [
        [
          "put",
          1,
          7
        ],
        [
          "put",
          2,
          8
        ],
        [
          "get",
          1
        ],
        [
          "put",
          3,
          9
        ],
        [
          "get",
          2
        ],
        [
          "get",
          3
        ]
      ]
    ],
    "expected": [
      7,
      null,
      9
    ]
  },
  {
    "args": [
      0,
      [
        [
          "put",
          1,
          2
        ],
        [
          "get",
          1
        ]
      ]
    ],
    "expected": [
      null
    ]
  }
]
```

Hint: An ordered mapping tracks recency and supports endpoint eviction.

Reference complexity: O(n) expected time, O(capacity) space plus output


## 09 Binary trees


### PYDSA-081 · Binary tree inorder

Trees use nested [value,left,right] lists; an empty subtree is None. Return node values in left-root-right order.

Signature: `solve(tree)`

Examples:
```json
[
  {
    "args": [
      [
        5,
        [
          2,
          null,
          null
        ],
        [
          9,
          [
            7,
            null,
            null
          ],
          null
        ]
      ]
    ],
    "expected": [
      2,
      5,
      7,
      9
    ]
  },
  {
    "args": [
      null
    ],
    "expected": []
  }
]
```

Hint: Visit the left subtree before the node.

Reference complexity: O(n*h) worst-case list-copy work, O(n+h) peak space; h is height


### PYDSA-082 · Binary tree levels

Trees use nested [value,left,right] lists; an empty subtree is None. Return a list of levels from root downward, each in left-to-right order.

Signature: `solve(tree)`

Examples:
```json
[
  {
    "args": [
      [
        5,
        [
          2,
          null,
          null
        ],
        [
          9,
          [
            7,
            null,
            null
          ],
          null
        ]
      ]
    ],
    "expected": [
      [
        5
      ],
      [
        2,
        9
      ],
      [
        7
      ]
    ]
  },
  {
    "args": [
      null
    ],
    "expected": []
  }
]
```

Hint: Process the current queue length as one level.

Reference complexity: O(n) time and output space


### PYDSA-083 · Height in nodes

Trees use nested [value,left,right] lists; an empty subtree is None. Return the number of nodes on a longest root-to-leaf path. The empty tree has height 0.

Signature: `solve(tree)`

Examples:
```json
[
  {
    "args": [
      [
        4,
        [
          2,
          [
            1,
            null,
            null
          ],
          null
        ],
        null
      ]
    ],
    "expected": 3
  },
  {
    "args": [
      null
    ],
    "expected": 0
  }
]
```

Hint: A node contributes one above its taller subtree.

Reference complexity: O(n) time, O(h) recursion space


### PYDSA-084 · Height-balanced tree

Trees use nested [value,left,right] lists; an empty subtree is None. Return whether every node has left and right subtree heights differing by at most one.

Signature: `solve(tree)`

Examples:
```json
[
  {
    "args": [
      [
        1,
        [
          2,
          null,
          null
        ],
        [
          3,
          null,
          null
        ]
      ]
    ],
    "expected": true
  },
  {
    "args": [
      [
        1,
        [
          2,
          [
            3,
            null,
            null
          ],
          null
        ],
        null
      ]
    ],
    "expected": false
  }
]
```

Hint: Return a failure sentinel along with subtree height.

Reference complexity: O(n) time, O(h) recursion space


### PYDSA-085 · Strict binary search tree

Trees use nested [value,left,right] lists; an empty subtree is None. Values are integers. Return whether every left descendant is strictly smaller and every right descendant strictly larger than its ancestor; duplicates are invalid.

Signature: `solve(tree)`

Examples:
```json
[
  {
    "args": [
      [
        5,
        [
          2,
          null,
          null
        ],
        [
          9,
          [
            7,
            null,
            null
          ],
          null
        ]
      ]
    ],
    "expected": true
  },
  {
    "args": [
      [
        5,
        [
          2,
          null,
          [
            6,
            null,
            null
          ]
        ],
        null
      ]
    ],
    "expected": false
  }
]
```

Hint: Pass ancestor bounds down the recursion.

Reference complexity: O(n) time, O(h) space


### PYDSA-086 · Root-to-leaf total

Trees use nested [value,left,right] lists; an empty subtree is None. Given an integer target, return whether any root-to-leaf path sums to target. An empty tree has no qualifying path, even for target 0.

Signature: `solve(tree, target)`

Examples:
```json
[
  {
    "args": [
      [
        4,
        [
          1,
          null,
          null
        ],
        [
          3,
          null,
          null
        ]
      ],
      7
    ],
    "expected": true
  },
  {
    "args": [
      [
        4,
        [
          1,
          null,
          null
        ],
        null
      ],
      4
    ],
    "expected": false
  }
]
```

Hint: Only test completion at a leaf.

Reference complexity: O(n) time, O(h) recursion space


## 10 Graphs


### PYDSA-087 · Unweighted graph distances

Given n vertices 0..n-1, undirected edges [u,v], and valid start, return shortest edge-count distances from start; unreachable vertices get -1. n >= 1.

Signature: `solve(n, edges, start)`

Examples:
```json
[
  {
    "args": [
      5,
      [
        [
          0,
          1
        ],
        [
          1,
          2
        ],
        [
          0,
          3
        ]
      ],
      0
    ],
    "expected": [
      0,
      1,
      2,
      1,
      -1
    ]
  },
  {
    "args": [
      1,
      [],
      0
    ],
    "expected": [
      0
    ]
  }
]
```

Hint: BFS discovers vertices in increasing distance.

Reference complexity: O(V+E) time and space


### PYDSA-088 · Undirected connected components

Given n >= 0 vertices and undirected edges, return the number of connected components, including isolated vertices.

Signature: `solve(n, edges)`

Examples:
```json
[
  {
    "args": [
      5,
      [
        [
          0,
          1
        ],
        [
          2,
          3
        ]
      ]
    ],
    "expected": 3
  },
  {
    "args": [
      0,
      []
    ],
    "expected": 0
  }
]
```

Hint: Start a traversal at each still-unseen vertex.

Reference complexity: O(V+E) time and space


### PYDSA-089 · Smallest available topological order

Given n >= 0 vertices and directed edges [before,after], return a topological order, always choosing the smallest currently available vertex. Return [] if a directed cycle exists.

Signature: `solve(n, edges)`

Examples:
```json
[
  {
    "args": [
      4,
      [
        [
          0,
          2
        ],
        [
          1,
          2
        ],
        [
          2,
          3
        ]
      ]
    ],
    "expected": [
      0,
      1,
      2,
      3
    ]
  },
  {
    "args": [
      2,
      [
        [
          0,
          1
        ],
        [
          1,
          0
        ]
      ]
    ],
    "expected": []
  }
]
```

Hint: Combine indegrees with a min-heap of ready vertices.

Reference complexity: O(E+V log V) time, O(V+E) space


### PYDSA-090 · Count four-neighbor islands

Given [] or a rectangular grid of 0 and 1 with nonempty rows, count connected groups of 1 using horizontal and vertical adjacency. Do not modify the grid.

Signature: `solve(grid)`

Examples:
```json
[
  {
    "args": [
      [
        [
          1,
          0,
          1
        ],
        [
          1,
          0,
          0
        ],
        [
          0,
          1,
          1
        ]
      ]
    ],
    "expected": 3
  },
  {
    "args": [
      [
        [
          1,
          0
        ],
        [
          0,
          1
        ]
      ]
    ],
    "expected": 2
  }
]
```

Hint: Flood-fill each newly discovered land cell.

Reference complexity: O(rows*columns) time and space


### PYDSA-091 · Nonnegative directed shortest paths

Given n >= 1 vertices, directed edges [u,v,nonnegative_weight], and valid start, return shortest path costs. Use None for unreachable vertices; zero-weight edges and parallel edges are allowed.

Signature: `solve(n, edges, start)`

Examples:
```json
[
  {
    "args": [
      4,
      [
        [
          0,
          1,
          7
        ],
        [
          0,
          2,
          2
        ],
        [
          2,
          1,
          1
        ]
      ],
      0
    ],
    "expected": [
      0,
      3,
      2,
      null
    ]
  },
  {
    "args": [
      2,
      [
        [
          0,
          1,
          0
        ]
      ],
      0
    ],
    "expected": [
      0,
      0
    ]
  }
]
```

Hint: Ignore heap entries that no longer match the best distance.

Reference complexity: O((V+E) log(V+E+1)) time, O(V+E) space


### PYDSA-092 · Two-color an undirected graph

Given n vertices and undirected edges, return whether vertices can be assigned two colors with opposite colors across every edge. Disconnected graphs and self-loops are allowed.

Signature: `solve(n, edges)`

Examples:
```json
[
  {
    "args": [
      3,
      [
        [
          0,
          1
        ],
        [
          1,
          2
        ],
        [
          2,
          0
        ]
      ]
    ],
    "expected": false
  },
  {
    "args": [
      4,
      [
        [
          0,
          1
        ],
        [
          2,
          3
        ]
      ]
    ],
    "expected": true
  }
]
```

Hint: Every component needs its own initial color.

Reference complexity: O(V+E) time and space


### PYDSA-093 · Minimum spanning tree cost

Given n >= 0 vertices and undirected weighted edges [u,v,w], return the minimum spanning tree cost or None if disconnected. Weights may be negative; n=0 or n=1 has cost 0.

Signature: `solve(n, edges)`

Examples:
```json
[
  {
    "args": [
      3,
      [
        [
          0,
          1,
          5
        ],
        [
          1,
          2,
          2
        ],
        [
          0,
          2,
          9
        ]
      ]
    ],
    "expected": 7
  },
  {
    "args": [
      3,
      [
        [
          0,
          1,
          1
        ]
      ]
    ],
    "expected": null
  }
]
```

Hint: Sort edges and use disjoint sets to reject cycles.

Reference complexity: O(E log E + V) time, O(V+E) space


## 11 Dynamic programming


### PYDSA-094 · Fibonacci with constant state

Given n >= 0, return F(n), where F(0)=0, F(1)=1, and F(n)=F(n-1)+F(n-2).

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      0
    ],
    "expected": 0
  },
  {
    "args": [
      1
    ],
    "expected": 1
  }
]
```

Hint: Keep only the two preceding values.

Reference complexity: O(n) additions, O(1) big-integer variables


### PYDSA-095 · One- or two-step staircase

Given n >= 0 stairs, return the number of ordered ways to reach the top using moves of 1 or 2. There is one empty way to climb 0 stairs.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      0
    ],
    "expected": 1
  },
  {
    "args": [
      4
    ],
    "expected": 5
  }
]
```

Hint: Condition on the size of the final move.

Reference complexity: O(n) additions, O(1) big-integer variables


### PYDSA-096 · Fewest reusable coins

Given positive integer coin denominations and amount >= 0, return the fewest coins totaling amount. Each denomination may be reused; return -1 if impossible.

Signature: `solve(coins, amount)`

Examples:
```json
[
  {
    "args": [
      [
        1,
        4,
        6
      ],
      8
    ],
    "expected": 2
  },
  {
    "args": [
      [
        4
      ],
      7
    ],
    "expected": -1
  }
]
```

Hint: Store the best answer for every smaller total.

Reference complexity: O(amount * number of coins) time, O(amount) space


### PYDSA-097 · Zero-one knapsack

Items are [nonnegative weight, nonnegative value]. Given nonnegative integer capacity, return the greatest attainable value when each item may be selected at most once. Zero-weight items are allowed.

Signature: `solve(items, capacity)`

Examples:
```json
[
  {
    "args": [
      [
        [
          2,
          6
        ],
        [
          3,
          10
        ],
        [
          4,
          12
        ]
      ],
      5
    ],
    "expected": 16
  },
  {
    "args": [
      [
        [
          0,
          5
        ],
        [
          1,
          2
        ]
      ],
      0
    ],
    "expected": 5
  }
]
```

Hint: Update capacities backward so an item is not reused.

Reference complexity: O(n*(capacity+1)) time, O(capacity+1) space


### PYDSA-098 · Longest common subsequence length

Given two strings, return the length of their longest common subsequence. A subsequence may skip characters while retaining order.

Signature: `solve(first, second)`

Examples:
```json
[
  {
    "args": [
      "stone",
      "longest"
    ],
    "expected": 3
  },
  {
    "args": [
      "abc",
      "ac"
    ],
    "expected": 2
  }
]
```

Hint: When final characters match, extend the previous diagonal.

Reference complexity: O(n*m+n+m) time, O(m+1) space


### PYDSA-099 · Unit-cost edit distance

Return the minimum number of single-character insertions, deletions, and substitutions needed to transform first into second.

Signature: `solve(first, second)`

Examples:
```json
[
  {
    "args": [
      "cat",
      "cut"
    ],
    "expected": 1
  },
  {
    "args": [
      "",
      "robot"
    ],
    "expected": 5
  }
]
```

Hint: Choose among the three possible final edits.

Reference complexity: O(n*m+n+m) time, O(m+1) space


### PYDSA-100 · Strictly increasing subsequence length

Given integers, return the length of the longest strictly increasing subsequence. Equal values cannot extend it. Aim for O(n log n) time.

Signature: `solve(values)`

Examples:
```json
[
  {
    "args": [
      [
        4,
        2,
        3,
        1,
        5
      ]
    ],
    "expected": 3
  },
  {
    "args": [
      [
        7,
        7,
        7
      ]
    ],
    "expected": 1
  }
]
```

Hint: For each length, keep the smallest possible ending value.

Reference complexity: O(n log(n+1)) time, O(n) space


## 12 Backtracking


### PYDSA-101 · All subsets of distinct integers

Given distinct integers, return every subset as a sorted list; return the outer list in lexicographic order. The empty subset is included.

Signature: `solve(values)`

Examples:
```json
[
  {
    "args": [
      [
        3,
        1
      ]
    ],
    "expected": [
      [],
      [
        1
      ],
      [
        1,
        3
      ],
      [
        3
      ]
    ]
  },
  {
    "args": [
      []
    ],
    "expected": [
      []
    ]
  }
]
```

Hint: Choose whether to include each value.

Reference complexity: O(n^2*2^n) conservative bound including lexicographic sorting and output


### PYDSA-102 · Unique permutations

Given integers that may repeat, return all distinct permutations in lexicographic order. [] has one permutation, the empty list.

Signature: `solve(values)`

Examples:
```json
[
  {
    "args": [
      [
        2,
        1,
        1
      ]
    ],
    "expected": [
      [
        1,
        1,
        2
      ],
      [
        1,
        2,
        1
      ],
      [
        2,
        1,
        1
      ]
    ]
  },
  {
    "args": [
      []
    ],
    "expected": [
      []
    ]
  }
]
```

Hint: At a depth, skip a repeated choice unless its predecessor is already used.

Reference complexity: O(n*n!) worst-case time and output space


### PYDSA-103 · Reusable combinations totaling a target

Given distinct positive candidate integers and target >= 0, return all nondecreasing combinations summing to target, in lexicographic order. Candidates may be reused. Target 0 has one empty combination.

Signature: `solve(candidates, target)`

Examples:
```json
[
  {
    "args": [
      [
        2,
        3,
        5
      ],
      7
    ],
    "expected": [
      [
        2,
        2,
        3
      ],
      [
        2,
        5
      ]
    ]
  },
  {
    "args": [
      [
        4
      ],
      3
    ],
    "expected": []
  }
]
```

Hint: Restrict the next index to avoid generating different orders of the same combination.

Reference complexity: Exponential time/output in target; O(target/min_candidate) recursion depth when nonempty


### PYDSA-104 · Balanced parenthesis strings

Given n >= 0 pairs, return all balanced parenthesis strings in lexicographic order. For n=0 return [""].

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      2
    ],
    "expected": [
      "(())",
      "()()"
    ]
  },
  {
    "args": [
      0
    ],
    "expected": [
      ""
    ]
  }
]
```

Hint: Never close more parentheses than have been opened.

Reference complexity: O(n*C_n) time and output for n>0, where C_n is the nth Catalan number


### PYDSA-105 · Count nonattacking queen boards

Given 0 <= n <= 10, count placements of n queens on an n-by-n board with exactly one queen per row and no shared columns or diagonals. The empty board has one placement.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      0
    ],
    "expected": 1
  },
  {
    "args": [
      1
    ],
    "expected": 1
  }
]
```

Hint: Track occupied columns and the two diagonal identifiers.

Reference complexity: O(n*n!) conservative time bound, O(n) auxiliary space


## 13 Pattern printing


### PYDSA-106 · Growing left triangle

Return a list of output lines, rather than printing them. Preserve leading spaces and use no trailing spaces. n >= 0. For rows i=1..n, line i contains i consecutive stars.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      3
    ],
    "expected": [
      "*",
      "**",
      "***"
    ]
  },
  {
    "args": [
      0
    ],
    "expected": []
  }
]
```

Hint: The row number is the number of stars.

Reference complexity: O(n^2) characters of time and output


### PYDSA-107 · Shrinking left triangle

Return a list of output lines, rather than printing them. Preserve leading spaces and use no trailing spaces. n >= 0. Output n stars, then n-1, down to one star.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      3
    ],
    "expected": [
      "***",
      "**",
      "*"
    ]
  },
  {
    "args": [
      0
    ],
    "expected": []
  }
]
```

Hint: Count the row width downward.

Reference complexity: O(n^2) characters of time and output


### PYDSA-108 · Right-aligned growing triangle

Return a list of output lines, rather than printing them. Preserve leading spaces and use no trailing spaces. n >= 0. Each line has width n: row i=1..n has n-i spaces followed by i stars.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      3
    ],
    "expected": [
      "  *",
      " **",
      "***"
    ]
  },
  {
    "args": [
      0
    ],
    "expected": []
  }
]
```

Hint: The spaces and stars together occupy n columns.

Reference complexity: O(n^2) characters of time and output


### PYDSA-109 · Centered solid pyramid

Return a list of output lines, rather than printing them. Preserve leading spaces and use no trailing spaces. n >= 0. For i=1..n, output n-i spaces followed by 2*i-1 consecutive stars.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      3
    ],
    "expected": [
      "  *",
      " ***",
      "*****"
    ]
  },
  {
    "args": [
      0
    ],
    "expected": []
  }
]
```

Hint: The star count increases by two each row.

Reference complexity: O(n^2) characters of time and output


### PYDSA-110 · Inverted centered pyramid

Return a list of output lines, rather than printing them. Preserve leading spaces and use no trailing spaces. n >= 0. Output the centered solid pyramid rows in reverse order.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      3
    ],
    "expected": [
      "*****",
      " ***",
      "  *"
    ]
  },
  {
    "args": [
      0
    ],
    "expected": []
  }
]
```

Hint: Reverse the row-size range.

Reference complexity: O(n^2) characters of time and output


### PYDSA-111 · Hollow centered pyramid

Return a list of output lines, rather than printing them. Preserve leading spaces and use no trailing spaces. n >= 0. Use the same outer shape as a solid centered pyramid; keep only its two sloping borders and its entire bottom row.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      4
    ],
    "expected": [
      "   *",
      "  * *",
      " *   *",
      "*******"
    ]
  },
  {
    "args": [
      1
    ],
    "expected": [
      "*"
    ]
  }
]
```

Hint: Handle the tip and filled base separately.

Reference complexity: O(n^2) characters of time and output


### PYDSA-112 · Solid star diamond

Return a list of output lines, rather than printing them. Preserve leading spaces and use no trailing spaces. n >= 0. Use row sizes 1..n followed by n-1..1. A size-i row has n-i leading spaces and 2*i-1 stars. n=0 returns [].

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      3
    ],
    "expected": [
      "  *",
      " ***",
      "*****",
      " ***",
      "  *"
    ]
  },
  {
    "args": [
      1
    ],
    "expected": [
      "*"
    ]
  }
]
```

Hint: Use the widest row exactly once.

Reference complexity: O(n^2) characters of time and output


### PYDSA-113 · Hollow star diamond

Return a list of output lines, rather than printing them. Preserve leading spaces and use no trailing spaces. n >= 0. Use diamond row sizes 1..n then n-1..1. A size-1 row has one star; other rows have two stars separated by 2*i-3 spaces. Prefix each row with n-i spaces.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      3
    ],
    "expected": [
      "  *",
      " * *",
      "*   *",
      " * *",
      "  *"
    ]
  },
  {
    "args": [
      0
    ],
    "expected": []
  }
]
```

Hint: Only the first and last star of each row survive.

Reference complexity: O(n^2) characters of time and output


### PYDSA-114 · Number staircase

Return a list of output lines, rather than printing them. Preserve leading spaces and use no trailing spaces. n >= 0. Row i=1..n contains integers 1 through i separated by single spaces.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      3
    ],
    "expected": [
      "1",
      "1 2",
      "1 2 3"
    ]
  },
  {
    "args": [
      0
    ],
    "expected": []
  }
]
```

Hint: Build tokens before joining with spaces.

Reference complexity: O(n^2 log(n+1)) output characters conservatively


### PYDSA-115 · Continuous number triangle

Return a list of output lines, rather than printing them. Preserve leading spaces and use no trailing spaces. n >= 0. Fill rows of lengths 1 through n using consecutive positive integers beginning at 1. Separate numbers with one space.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      3
    ],
    "expected": [
      "1",
      "2 3",
      "4 5 6"
    ]
  },
  {
    "args": [
      0
    ],
    "expected": []
  }
]
```

Hint: Keep the next unused number between rows.

Reference complexity: O(n^2 log(n+1)) output characters conservatively


### PYDSA-116 · Pascal coefficient rows

Return a list of output lines, rather than printing them. Preserve leading spaces and use no trailing spaces. n >= 0. Return the first n rows of Pascal's triangle as single-space-separated numbers, starting with row 1. No centering spaces.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      4
    ],
    "expected": [
      "1",
      "1 1",
      "1 2 1",
      "1 3 3 1"
    ]
  },
  {
    "args": [
      0
    ],
    "expected": []
  }
]
```

Hint: Adjacent coefficients add to form the next row.

Reference complexity: O(n^2) big-integer additions; output character count grows faster


### PYDSA-117 · Star butterfly

Return a list of output lines, rather than printing them. Preserve leading spaces and use no trailing spaces. n >= 0. Use sizes 1..n then n-1..1. A size-i row contains i stars, 2*(n-i) spaces, and i more stars. n=0 returns [].

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      3
    ],
    "expected": [
      "*    *",
      "**  **",
      "******",
      "**  **",
      "*    *"
    ]
  },
  {
    "args": [
      1
    ],
    "expected": [
      "**"
    ]
  }
]
```

Hint: The middle gap shrinks by two until the wings meet.

Reference complexity: O(n^2) characters of time and output


### PYDSA-118 · Solid star hourglass

Return a list of output lines, rather than printing them. Preserve leading spaces and use no trailing spaces. n >= 0. Use sizes n..1 followed by 2..n. A size-i row has n-i leading spaces and 2*i-1 stars. n=0 returns [].

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      3
    ],
    "expected": [
      "*****",
      " ***",
      "  *",
      " ***",
      "*****"
    ]
  },
  {
    "args": [
      0
    ],
    "expected": []
  }
]
```

Hint: The narrowest row appears only once.

Reference complexity: O(n^2) characters of time and output


### PYDSA-119 · Alternating binary triangle

Return a list of output lines, rather than printing them. Preserve leading spaces and use no trailing spaces. n >= 0. Row i uses zero-based row index i=0..n-1 and contains i+1 tokens. Token j is 1 when i+j is even and 0 otherwise. Separate tokens by one space.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      4
    ],
    "expected": [
      "1",
      "0 1",
      "1 0 1",
      "0 1 0 1"
    ]
  },
  {
    "args": [
      0
    ],
    "expected": []
  }
]
```

Hint: Use the parity of row plus column.

Reference complexity: O(n^2) characters of time and output


### PYDSA-120 · Concentric numbered square

Given 1 <= n <= 9, return a (2*n-1)-by-(2*n-1) square. Outer cells contain n, the next ring n-1, and the center 1. Separate values by one space; no leading or trailing spaces.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      3
    ],
    "expected": [
      "3 3 3 3 3",
      "3 2 2 2 3",
      "3 2 1 2 3",
      "3 2 2 2 3",
      "3 3 3 3 3"
    ]
  },
  {
    "args": [
      1
    ],
    "expected": [
      "1"
    ]
  }
]
```

Hint: A cell's ring is its minimum distance to any border.

Reference complexity: O(n^2) characters of time and output


## 14 More star pattern families


### PYDSA-121 · Solid star square

Return a list of output lines, rather than printing them. Preserve leading spaces and use no trailing spaces. n >= 0. Output n lines containing n consecutive stars.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      3
    ],
    "expected": [
      "***",
      "***",
      "***"
    ]
  },
  {
    "args": [
      0
    ],
    "expected": []
  }
]
```

Hint: Describe which row and column coordinates should contain a star.

Reference complexity: O(n^2) characters of time and output


### PYDSA-122 · Hollow star square

Return a list of output lines, rather than printing them. Preserve leading spaces and use no trailing spaces. n >= 0. Output the border of an n-by-n square.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      3
    ],
    "expected": [
      "***",
      "* *",
      "***"
    ]
  },
  {
    "args": [
      0
    ],
    "expected": []
  }
]
```

Hint: Describe which row and column coordinates should contain a star.

Reference complexity: O(n^2) characters of time and output


### PYDSA-123 · Solid star rectangle

Given nonnegative rows and columns, return that many rows of columns stars. If either dimension is zero, return []. No trailing spaces.

Signature: `solve(rows, columns)`

Examples:
```json
[
  {
    "args": [
      2,
      4
    ],
    "expected": [
      "****",
      "****"
    ]
  },
  {
    "args": [
      0,
      3
    ],
    "expected": []
  }
]
```

Hint: Repeat a fixed row.

Reference complexity: O(rows*columns) output characters


### PYDSA-124 · Hollow star rectangle

Given nonnegative rows and columns, return the rectangle border as a list of lines without trailing spaces. If either dimension is zero, return []. Thin rectangles are entirely filled.

Signature: `solve(rows, columns)`

Examples:
```json
[
  {
    "args": [
      3,
      5
    ],
    "expected": [
      "*****",
      "*   *",
      "*****"
    ]
  },
  {
    "args": [
      1,
      3
    ],
    "expected": [
      "***"
    ]
  }
]
```

Hint: A border cell lies on an extreme row or column.

Reference complexity: O(rows*columns) characters of time and output


### PYDSA-125 · Hollow growing left triangle

Return a list of output lines, rather than printing them. Preserve leading spaces and use no trailing spaces. n >= 0. Row r=0..n-1 spans columns 0..r. Keep its left and sloping borders and fill the final row.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      4
    ],
    "expected": [
      "*",
      "**",
      "* *",
      "****"
    ]
  },
  {
    "args": [
      0
    ],
    "expected": []
  }
]
```

Hint: Describe which row and column coordinates should contain a star.

Reference complexity: O(n^2) characters of time and output


### PYDSA-126 · Hollow shrinking left triangle

Return a list of output lines, rather than printing them. Preserve leading spaces and use no trailing spaces. n >= 0. The first row contains n stars. Later rows have width n-r and retain only their first and last stars.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      4
    ],
    "expected": [
      "****",
      "* *",
      "**",
      "*"
    ]
  },
  {
    "args": [
      0
    ],
    "expected": []
  }
]
```

Hint: Describe which row and column coordinates should contain a star.

Reference complexity: O(n^2) characters of time and output


### PYDSA-127 · Hollow growing right triangle

Return a list of output lines, rather than printing them. Preserve leading spaces and use no trailing spaces. n >= 0. The shape is right-aligned in n columns. Keep its right and sloping borders; fill its final row.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      4
    ],
    "expected": [
      "   *",
      "  **",
      " * *",
      "****"
    ]
  },
  {
    "args": [
      0
    ],
    "expected": []
  }
]
```

Hint: Describe which row and column coordinates should contain a star.

Reference complexity: O(n^2) characters of time and output


### PYDSA-128 · Solid shrinking right triangle

Return a list of output lines, rather than printing them. Preserve leading spaces and use no trailing spaces. n >= 0. Row r=0..n-1 contains r leading spaces followed by n-r stars.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      3
    ],
    "expected": [
      "***",
      " **",
      "  *"
    ]
  },
  {
    "args": [
      0
    ],
    "expected": []
  }
]
```

Hint: Describe which row and column coordinates should contain a star.

Reference complexity: O(n^2) characters of time and output


### PYDSA-129 · Hollow shrinking right triangle

Return a list of output lines, rather than printing them. Preserve leading spaces and use no trailing spaces. n >= 0. Start with a filled n-star row. Row r thereafter keeps stars at columns r and n-1.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      4
    ],
    "expected": [
      "****",
      " * *",
      "  **",
      "   *"
    ]
  },
  {
    "args": [
      0
    ],
    "expected": []
  }
]
```

Hint: Describe which row and column coordinates should contain a star.

Reference complexity: O(n^2) characters of time and output


### PYDSA-130 · Solid slanted rhombus

Return a list of output lines, rather than printing them. Preserve leading spaces and use no trailing spaces. n >= 0. Row r=0..n-1 has n-1-r leading spaces followed by n stars.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      3
    ],
    "expected": [
      "  ***",
      " ***",
      "***"
    ]
  },
  {
    "args": [
      0
    ],
    "expected": []
  }
]
```

Hint: Keep the star width fixed while reducing the indentation.

Reference complexity: O(n^2) output characters


### PYDSA-131 · Hollow slanted rhombus

Return a list of output lines, rather than printing them. Preserve leading spaces and use no trailing spaces. n >= 0. Use n rows with n-1-r leading spaces. First and last rows contain n stars; other rows keep only the first and last star of the n-column body.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      3
    ],
    "expected": [
      "  ***",
      " * *",
      "***"
    ]
  },
  {
    "args": [
      0
    ],
    "expected": []
  }
]
```

Hint: Construct the body separately from its indentation.

Reference complexity: O(n^2) output characters


### PYDSA-132 · Oppositely slanted rhombus

Return a list of output lines, rather than printing them. Preserve leading spaces and use no trailing spaces. n >= 0. Row r=0..n-1 has r leading spaces followed by n stars.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      3
    ],
    "expected": [
      "***",
      " ***",
      "  ***"
    ]
  },
  {
    "args": [
      0
    ],
    "expected": []
  }
]
```

Hint: Increase the indentation by one each row.

Reference complexity: O(n^2) output characters


### PYDSA-133 · Hollow star hourglass

Return a list of output lines, rather than printing them. Preserve leading spaces and use no trailing spaces. n >= 0. Use size sequence n..1,2..n. Prefix a size-i line with n-i spaces; fill size-n lines, use one star for size 1, and keep two boundary stars for all others.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      3
    ],
    "expected": [
      "*****",
      " * *",
      "  *",
      " * *",
      "*****"
    ]
  },
  {
    "args": [
      0
    ],
    "expected": []
  }
]
```

Hint: Separate the filled rims, narrow center, and hollow sides.

Reference complexity: O(n^2) output characters


### PYDSA-134 · Plus sign

Return a list of output lines, rather than printing them. Preserve leading spaces and use no trailing spaces. n >= 0. Use a square of side 2*n-1. Fill its central row and column.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      3
    ],
    "expected": [
      "  *",
      "  *",
      "*****",
      "  *",
      "  *"
    ]
  },
  {
    "args": [
      0
    ],
    "expected": []
  }
]
```

Hint: Describe which row and column coordinates should contain a star.

Reference complexity: O(n^2) characters of time and output


### PYDSA-135 · X sign

Return a list of output lines, rather than printing them. Preserve leading spaces and use no trailing spaces. n >= 0. Use an n-by-n square and place stars on both diagonals.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      3
    ],
    "expected": [
      "* *",
      " *",
      "* *"
    ]
  },
  {
    "args": [
      0
    ],
    "expected": []
  }
]
```

Hint: Describe which row and column coordinates should contain a star.

Reference complexity: O(n^2) characters of time and output


### PYDSA-136 · Descending diagonal

Return a list of output lines, rather than printing them. Preserve leading spaces and use no trailing spaces. n >= 0. Use n rows, putting one star at column r of row r.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      3
    ],
    "expected": [
      "*",
      " *",
      "  *"
    ]
  },
  {
    "args": [
      0
    ],
    "expected": []
  }
]
```

Hint: Describe which row and column coordinates should contain a star.

Reference complexity: O(n^2) characters of time and output


### PYDSA-137 · Ascending diagonal

Return a list of output lines, rather than printing them. Preserve leading spaces and use no trailing spaces. n >= 0. Use n rows, putting one star at column n-1-r of row r.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      3
    ],
    "expected": [
      "  *",
      " *",
      "*"
    ]
  },
  {
    "args": [
      0
    ],
    "expected": []
  }
]
```

Hint: Describe which row and column coordinates should contain a star.

Reference complexity: O(n^2) characters of time and output


### PYDSA-138 · Block letter Z

Return a list of output lines, rather than printing them. Preserve leading spaces and use no trailing spaces. n >= 0. Fill the first and last rows of an n-by-n grid and its upper-right to lower-left diagonal.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      3
    ],
    "expected": [
      "***",
      " *",
      "***"
    ]
  },
  {
    "args": [
      0
    ],
    "expected": []
  }
]
```

Hint: Describe which row and column coordinates should contain a star.

Reference complexity: O(n^2) characters of time and output


### PYDSA-139 · Block letter N

Return a list of output lines, rather than printing them. Preserve leading spaces and use no trailing spaces. n >= 0. In an n-by-n grid, fill both vertical sides and the upper-left to lower-right diagonal.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      3
    ],
    "expected": [
      "* *",
      "***",
      "* *"
    ]
  },
  {
    "args": [
      0
    ],
    "expected": []
  }
]
```

Hint: Describe which row and column coordinates should contain a star.

Reference complexity: O(n^2) characters of time and output


### PYDSA-140 · Block letter H

Return a list of output lines, rather than printing them. Preserve leading spaces and use no trailing spaces. n >= 0. In an n-by-n grid, fill both vertical sides and row n//2.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      3
    ],
    "expected": [
      "* *",
      "***",
      "* *"
    ]
  },
  {
    "args": [
      0
    ],
    "expected": []
  }
]
```

Hint: Describe which row and column coordinates should contain a star.

Reference complexity: O(n^2) characters of time and output


### PYDSA-141 · Block letter I

Return a list of output lines, rather than printing them. Preserve leading spaces and use no trailing spaces. n >= 0. In an n-by-n grid, fill the first and last rows and column n//2.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      3
    ],
    "expected": [
      "***",
      " *",
      "***"
    ]
  },
  {
    "args": [
      0
    ],
    "expected": []
  }
]
```

Hint: Describe which row and column coordinates should contain a star.

Reference complexity: O(n^2) characters of time and output


### PYDSA-142 · Block letter T

Return a list of output lines, rather than printing them. Preserve leading spaces and use no trailing spaces. n >= 0. In an n-by-n grid, fill the first row and column n//2.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      3
    ],
    "expected": [
      "***",
      " *",
      " *"
    ]
  },
  {
    "args": [
      0
    ],
    "expected": []
  }
]
```

Hint: Describe which row and column coordinates should contain a star.

Reference complexity: O(n^2) characters of time and output


### PYDSA-143 · Block letter L

Return a list of output lines, rather than printing them. Preserve leading spaces and use no trailing spaces. n >= 0. In an n-by-n grid, fill the first column and final row.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      3
    ],
    "expected": [
      "*",
      "*",
      "***"
    ]
  },
  {
    "args": [
      0
    ],
    "expected": []
  }
]
```

Hint: Describe which row and column coordinates should contain a star.

Reference complexity: O(n^2) characters of time and output


### PYDSA-144 · Block letter U

Return a list of output lines, rather than printing them. Preserve leading spaces and use no trailing spaces. n >= 0. In an n-by-n grid, fill both vertical sides and the final row.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      3
    ],
    "expected": [
      "* *",
      "* *",
      "***"
    ]
  },
  {
    "args": [
      0
    ],
    "expected": []
  }
]
```

Hint: Describe which row and column coordinates should contain a star.

Reference complexity: O(n^2) characters of time and output


### PYDSA-145 · Block letter V

Return a list of output lines, rather than printing them. Preserve leading spaces and use no trailing spaces. n >= 0. Use n rows and 2*n-1 columns. Row r has stars at r and 2*n-2-r.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      3
    ],
    "expected": [
      "*   *",
      " * *",
      "  *"
    ]
  },
  {
    "args": [
      0
    ],
    "expected": []
  }
]
```

Hint: Describe which row and column coordinates should contain a star.

Reference complexity: O(n^2) characters of time and output


### PYDSA-146 · Open-bottom triangular roof

Return a list of output lines, rather than printing them. Preserve leading spaces and use no trailing spaces. n >= 0. Use n rows and 2*n-1 columns. Row r has stars at n-1-r and n-1+r; keep the bottom hollow.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      3
    ],
    "expected": [
      "  *",
      " * *",
      "*   *"
    ]
  },
  {
    "args": [
      0
    ],
    "expected": []
  }
]
```

Hint: Describe which row and column coordinates should contain a star.

Reference complexity: O(n^2) characters of time and output


### PYDSA-147 · Block letter W

Return a list of output lines, rather than printing them. Preserve leading spaces and use no trailing spaces. n >= 0. Use n rows and 4*n-3 columns. Row r has stars at r, 2*n-2-r, 2*n-2+r, and 4*n-4-r. Coincident positions are drawn once.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      3
    ],
    "expected": [
      "*   *   *",
      " * * * *",
      "  *   *"
    ]
  },
  {
    "args": [
      0
    ],
    "expected": []
  }
]
```

Hint: Describe which row and column coordinates should contain a star.

Reference complexity: O(n^2) characters of time and output


### PYDSA-148 · Block letter M

Return a list of output lines, rather than printing them. Preserve leading spaces and use no trailing spaces. n >= 0. Use n rows and 2*n-1 columns. Fill both vertical sides plus the two diagonals beginning at the top corners and converging toward the center.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      3
    ],
    "expected": [
      "*   *",
      "** **",
      "* * *"
    ]
  },
  {
    "args": [
      0
    ],
    "expected": []
  }
]
```

Hint: Describe which row and column coordinates should contain a star.

Reference complexity: O(n^2) characters of time and output


### PYDSA-149 · Filled integer-grid circle

Given integer radius n >= 0, inspect coordinates x,y from -n through n. Draw a star when x*x+y*y <= n*n, otherwise a space. Return rows with trailing spaces removed. Radius 0 produces one star.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      2
    ],
    "expected": [
      "  *",
      " ***",
      "*****",
      " ***",
      "  *"
    ]
  },
  {
    "args": [
      0
    ],
    "expected": [
      "*"
    ]
  }
]
```

Hint: Test the squared distance instead of taking a square root.

Reference complexity: O(n^2) time and output characters


### PYDSA-150 · Boundary of an integer-grid circle

Given integer radius n >= 0, a cell is inside if x*x+y*y <= n*n. Draw an inside cell only when at least one of its four neighbors is outside. Inspect the bounding square -n..n, preserve leading spaces, and trim trailing spaces.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      2
    ],
    "expected": [
      "  *",
      " * *",
      "*   *",
      " * *",
      "  *"
    ]
  },
  {
    "args": [
      0
    ],
    "expected": [
      "*"
    ]
  }
]
```

Hint: A boundary cell has a neighboring position outside the disk.

Reference complexity: O(n^2) time and output characters


### PYDSA-151 · Solid left half diamond

Return a list of output lines, rather than printing them. Preserve leading spaces and use no trailing spaces. n >= 0. Use widths 1..n,n-1..1, with no indentation and that many stars per row.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      3
    ],
    "expected": [
      "*",
      "**",
      "***",
      "**",
      "*"
    ]
  },
  {
    "args": [
      0
    ],
    "expected": []
  }
]
```

Hint: Join growing and shrinking widths.

Reference complexity: O(n^2) output characters


### PYDSA-152 · Hollow left half diamond

Return a list of output lines, rather than printing them. Preserve leading spaces and use no trailing spaces. n >= 0. Use widths 1..n,n-1..1. Width 1 is one star; other widths have a star at each end with spaces between.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      4
    ],
    "expected": [
      "*",
      "**",
      "* *",
      "*  *",
      "* *",
      "**",
      "*"
    ]
  },
  {
    "args": [
      0
    ],
    "expected": []
  }
]
```

Hint: Fill only each row's endpoints.

Reference complexity: O(n^2) output characters


### PYDSA-153 · Solid right half diamond

Return a list of output lines, rather than printing them. Preserve leading spaces and use no trailing spaces. n >= 0. Use widths 1..n,n-1..1; right-align each row of stars in a field of width n.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      3
    ],
    "expected": [
      "  *",
      " **",
      "***",
      " **",
      "  *"
    ]
  },
  {
    "args": [
      0
    ],
    "expected": []
  }
]
```

Hint: Indentation is n minus the current width.

Reference complexity: O(n^2) output characters


### PYDSA-154 · Hollow right half diamond

Return a list of output lines, rather than printing them. Preserve leading spaces and use no trailing spaces. n >= 0. Use widths 1..n,n-1..1. Right-align each row in n columns and retain only its first and last star.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      3
    ],
    "expected": [
      "  *",
      " **",
      "* *",
      " **",
      "  *"
    ]
  },
  {
    "args": [
      0
    ],
    "expected": []
  }
]
```

Hint: Combine indentation with the hollow row body.

Reference complexity: O(n^2) output characters


### PYDSA-155 · Right arrow outline

Return a list of output lines, rather than printing them. Preserve leading spaces and use no trailing spaces. n >= 0. Use a square of side 2*n-1. Fill the central row; other rows have a star at column n-1+min(r,2*n-2-r).

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      3
    ],
    "expected": [
      "  *",
      "   *",
      "*****",
      "   *",
      "  *"
    ]
  },
  {
    "args": [
      0
    ],
    "expected": []
  }
]
```

Hint: Describe which row and column coordinates should contain a star.

Reference complexity: O(n^2) characters of time and output


### PYDSA-156 · Left arrow outline

Return a list of output lines, rather than printing them. Preserve leading spaces and use no trailing spaces. n >= 0. Use a square of side 2*n-1. Fill the central row; other rows have a star at column n-1-min(r,2*n-2-r).

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      3
    ],
    "expected": [
      "  *",
      " *",
      "*****",
      " *",
      "  *"
    ]
  },
  {
    "args": [
      0
    ],
    "expected": []
  }
]
```

Hint: Describe which row and column coordinates should contain a star.

Reference complexity: O(n^2) characters of time and output


### PYDSA-157 · Filled upward arrow

Return a list of output lines, rather than printing them. Preserve leading spaces and use no trailing spaces. n >= 0. Draw n centered pyramid rows with star widths 1,3,...,2*n-1, then append n-1 shaft rows containing a single star in column n-1.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      3
    ],
    "expected": [
      "  *",
      " ***",
      "*****",
      "  *",
      "  *"
    ]
  },
  {
    "args": [
      0
    ],
    "expected": []
  }
]
```

Hint: Add a narrow shaft after the triangular head.

Reference complexity: O(n^2) output characters


### PYDSA-158 · Filled downward arrow

Return a list of output lines, rather than printing them. Preserve leading spaces and use no trailing spaces. n >= 0. Draw n-1 shaft rows with a star in column n-1, then an inverted centered pyramid with widths 2*n-1 down to 1.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      3
    ],
    "expected": [
      "  *",
      "  *",
      "*****",
      " ***",
      "  *"
    ]
  },
  {
    "args": [
      0
    ],
    "expected": []
  }
]
```

Hint: Draw the shaft before the inverted head.

Reference complexity: O(n^2) output characters


### PYDSA-159 · Star checkerboard

Return a list of output lines, rather than printing them. Preserve leading spaces and use no trailing spaces. n >= 0. Use an n-by-n grid; draw a star exactly when row plus column is even. Trim each row on the right.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      3
    ],
    "expected": [
      "* *",
      " *",
      "* *"
    ]
  },
  {
    "args": [
      0
    ],
    "expected": []
  }
]
```

Hint: Describe which row and column coordinates should contain a star.

Reference complexity: O(n^2) characters of time and output


### PYDSA-160 · Eight-spoke star

Return a list of output lines, rather than printing them. Preserve leading spaces and use no trailing spaces. n >= 0. Use a square of side 2*n-1. Fill both diagonals, the central row, and the central column.

Signature: `solve(n)`

Examples:
```json
[
  {
    "args": [
      3
    ],
    "expected": [
      "* * *",
      " ***",
      "*****",
      " ***",
      "* * *"
    ]
  },
  {
    "args": [
      0
    ],
    "expected": []
  }
]
```

Hint: Describe which row and column coordinates should contain a star.

Reference complexity: O(n^2) characters of time and output
