"""Author an independent, reusable question bank. No site statements are imported."""
import ast
import csv
import hashlib
import json
import textwrap
from pathlib import Path

OUT = Path(__file__).resolve().parents[1]
Q = []

def add(topic, slug, title, statement, code, tests, hint, complexity, difficulty='Easy'):
    code = textwrap.dedent(code).strip() + '\n'
    tree = ast.parse(code)
    fn = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == 'solve')
    signature = ast.unparse(fn.args)
    Q.append(dict(id=f'PYDSA-{len(Q)+1:03d}',slug=slug,title=title,topic=topic,difficulty=difficulty,
                  language='python',statement=statement,signature=f'solve({signature})',
                  input_convention='Call solve with the positional arguments shown in each test. Return the result; do not print.',
                  examples=[dict(args=a,expected=e) for a,e in tests[:2]],
                  tests=[dict(args=a,expected=e) for a,e in tests],hint=hint,complexity=complexity,
                  solution=code,content_origin='Original study-pack exercise; not copied from the linked sites.',license='CC0-1.0'))

T='01 Python basics'
add(T,'receipt-total','Receipt total','Given nonnegative integer item prices and a nonnegative delivery fee, return the total bill.',
'''def solve(prices, delivery):
    return sum(prices) + delivery''',
[([[12,7,9],5],33),([[],0],0),([[0,0],4],4)],'Accumulate prices, then add the fee.','O(n) time, O(1) auxiliary space')
add(T,'temperature-label','Temperature label','Classify an integer Celsius reading: below 0 is frozen, 0 through 29 is mild, and 30 or above is hot. Return the lowercase label.',
'''def solve(celsius):
    return 'frozen' if celsius < 0 else 'mild' if celsius < 30 else 'hot' ''',
[([-3],'frozen'),([0],'mild'),([29],'mild'),([30],'hot')],'Check boundaries in increasing order.','O(1) time and space')
add(T,'ticket-price','Age-based ticket','A ticket costs 0 for ages below 6, 40 for ages 6 through 17, and 90 for ages 18 and above. Given a nonnegative integer age, return the cost.',
'''def solve(age):
    if age < 6: return 0
    if age < 18: return 40
    return 90''',
[([5],0),([6],40),([17],40),([18],90)],'Use two thresholds.','O(1) time and space')
add(T,'inclusive-even-sum','Sum even integers in a range','Given integers low <= high, return the sum of all even integers in the inclusive interval. Negative integers are allowed.',
'''def solve(low, high):
    first = low + low % 2
    count = max(0, (high - first) // 2 + 1)
    return count * (2 * first + 2 * (count - 1)) // 2''',
[([3,9],18),([-5,3],-4),([1,1],0),([2,2],2)],'Locate the first even number and use an arithmetic series.','O(1) arithmetic operations, O(1) space')
add(T,'countdown','Countdown list','Given n >= 0, return the integers from n down to 0, including both ends.',
'''def solve(n):
    return list(range(n, -1, -1))''',
[([4],[4,3,2,1,0]),([0],[0])],'Use a negative step.','O(n) time and output space')
add(T,'multiplication-row','Multiplication row','Given integer value and nonnegative count, return the first count positive multiples of value, starting with value * 1.',
'''def solve(value, count):
    return [value * i for i in range(1, count + 1)]''',
[([7,4],[7,14,21,28]),([-2,3],[-2,-4,-6]),([5,0],[])],'Generate indices beginning at one.','O(count) time and output space')
add(T,'seconds-clock','Split elapsed seconds','Given nonnegative total seconds, return [hours, minutes, seconds]. Hours may exceed 23; minutes and seconds must be below 60.',
'''def solve(total):
    hours, remainder = divmod(total, 3600)
    minutes, seconds = divmod(remainder, 60)
    return [hours, minutes, seconds]''',
[([3674],[1,1,14]),([0],[0,0,0]),([90061],[25,1,1])],'Apply divmod twice.','O(1) arithmetic operations and space')
add(T,'running-balance','Running balances','Given a starting integer balance and signed transaction amounts, return the balance after every transaction. Return [] when there are no transactions.',
'''def solve(start, transactions):
    result = []
    for value in transactions:
        start += value
        result.append(start)
    return result''',
[([20,[5,-8,2]],[25,17,19]),([0,[]],[]),([0,[-2]],[-2])],'Carry the current balance through the loop.','O(n) time and output space')
add(T,'leap-year','Gregorian leap year','Given a positive Gregorian calendar year, return whether it is a leap year.',
'''def solve(year):
    return year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)''',
[([2400],True),([2100],False),([2028],True),([2027],False)],'Century years need a divisibility check by 400.','O(1) arithmetic operations and space')
add(T,'grid-colour','Checkerboard cell','A board uses zero-based row and column coordinates. Cell (0,0) is light and each horizontal or vertical neighbor has the other color. Return light or dark for a nonnegative coordinate.',
'''def solve(row, column):
    return 'light' if (row + column) % 2 == 0 else 'dark' ''',
[([0,0],'light'),([2,3],'dark'),([7,7],'light')],'The parity of the coordinate sum determines the color.','O(1) time and space')

T='02 Number algorithms'
add(T,'digit-sum','Decimal digit sum','Return the sum of the decimal digits of abs(n), for any integer n.',
'''def solve(n):
    n = abs(n)
    result = 0
    while n:
        n, digit = divmod(n, 10)
        result += digit
    return result''',
[([-507],12),([0],0),([9991],28)],'Repeatedly divide by ten.','O(d) time and O(1) auxiliary integer variables; d is digit count')
add(T,'reverse-integer','Reverse decimal digits','Reverse the decimal digits of abs(n), drop resulting leading zeroes, and restore the original sign. Return an integer.',
'''def solve(n):
    sign, value, answer = (-1 if n < 0 else 1), abs(n), 0
    while value:
        value, digit = divmod(value, 10)
        answer = answer * 10 + digit
    return sign * answer''',
[([-3040],-403),([0],0),([810],18)],'Build a number from the rightmost digits.','O(d) arithmetic operations, O(1) integer variables')
add(T,'gcd','Greatest common divisor','Return the nonnegative greatest common divisor of integers a and b. Define gcd(0,0) as 0.',
'''def solve(a, b):
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a''',
[([54,24],6),([-18,12],6),([0,0],0),([0,9],9)],'Use the Euclidean remainder recurrence.','O(log(min(abs(a),abs(b))+1)) iterations, O(1) integer variables')
add(T,'lcm','Least common multiple','Return the nonnegative least common multiple of integers a and b. Return 0 if either input is 0.',
'''def solve(a, b):
    from math import gcd
    return abs(a // gcd(a, b) * b) if a and b else 0''',
[([12,18],36),([-6,15],30),([0,8],0)],'Divide by gcd before multiplying.','O(log(min(abs(a),abs(b))+1)) gcd iterations')
add(T,'prime-check','Primality check','Given an integer n, return True exactly when n is a prime number.',
'''def solve(n):
    if n < 2: return False
    divisor = 2
    while divisor * divisor <= n:
        if n % divisor == 0: return False
        divisor += 1
    return True''',
[([29],True),([49],False),([1],False),([-7],False),([2],True)],'A composite number has a factor at most its square root.','O(sqrt(n)) time for n>=2, O(1) space')
add(T,'sieve','Primes through a limit','Given n >= 0, return all prime integers <= n in ascending order.',
'''def solve(n):
    flags = [True] * (n + 1)
    if n >= 0: flags[0] = False
    if n >= 1: flags[1] = False
    p = 2
    while p * p <= n:
        if flags[p]:
            for multiple in range(p * p, n + 1, p): flags[multiple] = False
        p += 1
    return [i for i in range(2, n + 1) if flags[i]]''',
[([16],[2,3,5,7,11,13]),([0],[]),([2],[2])],'Cross out multiples beginning with p squared.','O(n log log n) time, O(n) space')
add(T,'factorial','Iterative factorial','Given n >= 0, return n factorial. Use iteration rather than recursion.',
'''def solve(n):
    result = 1
    for i in range(2, n + 1): result *= i
    return result''',
[([0],1),([6],720),([1],1)],'Begin with the multiplicative identity.','O(n) multiplications; big-integer output grows with n')
add(T,'fast-power','Integer exponentiation','Given integer base and exponent >= 0, return base ** exponent using repeated squaring. Define exponent zero to give 1, including base zero.',
'''def solve(base, exponent):
    result = 1
    while exponent:
        if exponent & 1: result *= base
        base *= base
        exponent //= 2
    return result''',
[([3,7],2187),([-2,5],-32),([0,0],1),([5,0],1)],'Read the exponent one binary digit at a time.','O(log(exponent+1)) big-integer multiplications')
add(T,'base-digits','Base conversion','Given n >= 0 and base between 2 and 16 inclusive, return n in that base using uppercase letters A through F.',
'''def solve(n, base):
    digits = '0123456789ABCDEF'
    if n == 0: return '0'
    result = []
    while n:
        n, rem = divmod(n, base)
        result.append(digits[rem])
    return ''.join(reversed(result))''',
[([45,2],'101101'),([255,16],'FF'),([0,8],'0')],'Remainders arrive in reverse output order.','O(log_base(n+1)) time and output space')
add(T,'prime-factors','Prime factor list','Given n >= 2, return its prime factors in ascending order, retaining repetitions.',
'''def solve(n):
    factors, d = [], 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1: factors.append(n)
    return factors''',
[([84],[2,2,3,7]),([17],[17]),([8],[2,2,2])],'Fully remove each candidate factor before advancing.','O(sqrt(n)) trial divisions, O(log n) output space')

T='03 Strings'
add(T,'reverse-words','Reverse word order','Split text on any whitespace and return its words in reverse order joined by single spaces. Empty or whitespace-only input returns an empty string.',
'''def solve(text):
    return ' '.join(reversed(text.split()))''',
[(['  red\tgreen blue  '],'blue green red'),([''],'')],'Use split without a separator to normalize whitespace.','O(n) time and space')
add(T,'ascii-palindrome','ASCII phrase palindrome','Input contains ASCII characters. Ignore everything except ASCII letters and digits, compare case-insensitively, and return whether the remaining sequence is a palindrome. An empty sequence is a palindrome.',
'''def solve(text):
    cleaned = ''.join(c.lower() for c in text if c.isascii() and c.isalnum())
    return cleaned == cleaned[::-1]''',
[(['Never odd, or even!'],True),(['robot'],False),(['--'],True)],'Normalize first, then compare both directions.','O(n) time and space')
add(T,'run-length','Run length encoding','Given a string, return a list of [character, count] pairs for consecutive equal-character runs. Return [] for an empty string.',
'''def solve(text):
    runs = []
    for c in text:
        if runs and runs[-1][0] == c: runs[-1][1] += 1
        else: runs.append([c, 1])
    return runs''',
[(['wwaaa!'],[['w',2],['a',3],['!',1]]),([''],[]),(['ab'],[['a',1],['b',1]])],'Only the latest run can be extended.','O(n) time, O(n) output space')
add(T,'anagram','Case-sensitive anagrams','Return whether two strings contain the same characters with the same multiplicities. Spaces and letter case are significant.',
'''def solve(first, second):
    from collections import Counter
    return Counter(first) == Counter(second)''',
[(['aabc','caba'],True),(['Ab','ab'],False),(['',''],True)],'Compare character counts.','O(n+m) time, O(k) space for distinct characters')
add(T,'first-unique','First unique character index','Return the zero-based index of the first character that occurs exactly once in text, or -1 if none exists.',
'''def solve(text):
    from collections import Counter
    counts = Counter(text)
    return next((i for i, c in enumerate(text) if counts[c] == 1), -1)''',
[(['swiss'],1),(['aabb'],-1),([''],-1),(['x'],0)],'Count first and scan in original order.','O(n) time, O(k) space')
add(T,'rotate-text','Rotate text right','Rotate text right by k positions, where k is any integer. Negative k rotates left. Empty text remains empty.',
'''def solve(text, k):
    if not text: return text
    k %= len(text)
    return text[-k:] + text[:-k] if k else text''',
[(['planet',2],'etplan'),(['abcd',-1],'bcda'),(['',5],''),(['abc',6],'abc')],'Reduce the shift modulo the length.','O(n) time and output space')
add(T,'longest-prefix','Common prefix','Given a list of strings, return their longest shared prefix. Return an empty string for an empty list.',
'''def solve(words):
    if not words: return ''
    prefix = words[0]
    for word in words[1:]:
        i = 0
        while i < min(len(prefix), len(word)) and prefix[i] == word[i]: i += 1
        prefix = prefix[:i]
        if not prefix: break
    return prefix''',
[([['stone','stove','stop']],'sto'),([[]],''),([['a','']],'')],'A prefix can only shrink as new words arrive.','O(total input characters) time, O(length of first word) temporary space')
add(T,'substring-positions','All overlapping matches','Given text and a nonempty pattern, return every zero-based start index where the pattern occurs, allowing overlaps.',
'''def solve(text, pattern):
    return [i for i in range(len(text) - len(pattern) + 1) if text.startswith(pattern, i)]''',
[(['ababa','aba'],[0,2]),(['aaaa','aa'],[0,1,2]),(['hi','long'],[])],'Try every possible starting position.','O(n*m) time, O(n) output space')
add(T,'caesar','ASCII Caesar shift','Shift every ASCII English letter by k positions modulo 26, preserving letter case. Leave other characters unchanged; k may be negative.',
'''def solve(text, k):
    result = []
    for c in text:
        if 'a' <= c <= 'z': result.append(chr((ord(c)-97+k)%26+97))
        elif 'A' <= c <= 'Z': result.append(chr((ord(c)-65+k)%26+65))
        else: result.append(c)
    return ''.join(result)''',
[(['Az-z!',2],'Cb-b!'),(['abc',-1],'zab'),(['42',7],'42')],'Use separate origins for uppercase and lowercase letters.','O(n) time and output space')
add(T,'unique-window','Longest distinct-character window','Return the length of the longest contiguous substring containing no repeated character.',
'''def solve(text):
    last, left, best = {}, 0, 0
    for right, c in enumerate(text):
        left = max(left, last.get(c, -1) + 1)
        last[c] = right
        best = max(best, right - left + 1)
    return best''',
[(['abcaefb'],5),(['aaaa'],1),([''],0),(['abba'],2)],'Move the left edge past a repeated character without moving it backward.','O(n) expected time, O(k) space','Medium')

T='04 Lists and matrices'
add(T,'stable-unique','Keep first occurrences','Given a list of integers, remove duplicates while preserving the order of each value\'s first appearance.',
'''def solve(values):
    return list(dict.fromkeys(values))''',
[([[4,2,4,1,2]],[4,2,1]),([[]],[]),([[7,7]],[7])],'Track which values have already appeared.','O(n) expected time, O(n) space')
add(T,'second-distinct','Second distinct largest','Return the second-largest distinct integer in values, or None when fewer than two distinct values exist.',
'''def solve(values):
    first = second = None
    for x in values:
        if first is None or x > first: second, first = first, x
        elif x != first and (second is None or x > second): second = x
    return second''',
[([[8,8,3,6]],6),([[5,5]],None),([[]],None),([[-4,-9,-6]],-6)],'Maintain the two largest distinct values.','O(n) time and O(1) auxiliary space')
add(T,'move-zeroes','Stable zero relocation','Return a new list with every zero moved to the end and the order of all nonzero integers preserved.',
'''def solve(values):
    nonzero = [x for x in values if x != 0]
    return nonzero + [0] * (len(values) - len(nonzero))''',
[([[0,5,0,-2,3]],[5,-2,3,0,0]),([[]],[]),([[0,0]],[0,0])],'Collect the nonzero values and count the remaining slots.','O(n) time and output space')
add(T,'prefix-range','Inclusive range totals','Given integer values and valid inclusive index pairs [left,right], return one sum per query. With no queries return [].',
'''def solve(values, queries):
    prefix = [0]
    for value in values: prefix.append(prefix[-1] + value)
    return [prefix[r+1]-prefix[l] for l,r in queries]''',
[([[2,-3,5,4],[[0,2],[2,3],[1,1]]],[4,9,-3]),([[],[]],[])],'A zero-prefixed cumulative sum handles the left boundary cleanly.','O(n+q) time, O(n+q) space')
add(T,'transpose','Rectangular matrix transpose','Given a nonempty rectangular matrix whose rows are nonempty, return its transpose. Also accept [] and return [].',
'''def solve(matrix):
    return [list(column) for column in zip(*matrix)] if matrix else []''',
[([[[1,2,3],[4,5,6]]],[[1,4],[2,5],[3,6]]),([[]],[]),([[[9]]],[[9]])],'Rows become columns.','O(rows*columns) time and output space')
add(T,'spiral','Clockwise matrix spiral','Given [] or a rectangular integer matrix with nonempty rows, return all entries in clockwise spiral order beginning at the top-left.',
'''def solve(matrix):
    if not matrix: return []
    top, bottom, left, right = 0, len(matrix)-1, 0, len(matrix[0])-1
    result = []
    while top <= bottom and left <= right:
        result.extend(matrix[top][left:right+1]); top += 1
        for r in range(top,bottom+1): result.append(matrix[r][right])
        right -= 1
        if top <= bottom:
            result.extend(matrix[bottom][left:right+1][::-1]); bottom -= 1
        if left <= right:
            for r in range(bottom,top-1,-1): result.append(matrix[r][left])
            left += 1
    return result''',
[([[[1,2,3],[4,5,6],[7,8,9]]],[1,2,3,6,9,8,7,4,5]),([[[1],[2],[3]]],[1,2,3]),([[]],[])],'Shrink four boundaries and guard against revisiting a final row or column.','O(rows*columns) time and output space','Medium')
add(T,'merge-intervals','Merge touching intervals','Given closed intervals [start,end] with start <= end, merge overlapping or endpoint-touching intervals. Return intervals sorted by start.',
'''def solve(intervals):
    merged = []
    for start, end in sorted(intervals):
        if merged and start <= merged[-1][1]: merged[-1][1] = max(merged[-1][1], end)
        else: merged.append([start, end])
    return merged''',
[([[[5,8],[1,3],[3,6],[10,11]]],[[1,8],[10,11]]),([[]],[]),([[[1,5],[2,3]]],[[1,5]])],'Sort starts, then extend the current merged endpoint.','O(n log n) time, O(n) space','Medium')
add(T,'product-except','Products excluding each position','Return a list where each position equals the product of all input values except that position. Do not use division. For a one-element list return [1]; [] returns [].',
'''def solve(values):
    result, prefix = [1] * len(values), 1
    for i, value in enumerate(values):
        result[i] = prefix
        prefix *= value
    suffix = 1
    for i in range(len(values)-1,-1,-1):
        result[i] *= suffix
        suffix *= values[i]
    return result''',
[([[2,3,4]],[12,8,6]),([[0,3,0]],[0,0,0]),([[7]],[1]),([[]],[])],'Combine the product to the left with the product to the right.','O(n) arithmetic operations, O(n) output and O(1) auxiliary variables','Medium')
add(T,'max-subarray','Maximum nonempty subarray sum','Given a nonempty integer list, return the largest sum of any nonempty contiguous subarray.',
'''def solve(values):
    current = best = values[0]
    for value in values[1:]:
        current = max(value, current + value)
        best = max(best, current)
    return best''',
[([[-3,4,-1,5,-8]],8),([[-5,-2,-9]],-2),([[0]],0)],'At each value, either extend the previous segment or start a new one.','O(n) time; this slice-based version uses O(n) temporary space','Medium')
add(T,'window-max','Maximum in each fixed window','Given integers values and 1 <= k <= len(values), return the maximum of each contiguous length-k window.',
'''def solve(values, k):
    from collections import deque
    candidates, answer = deque(), []
    for i, value in enumerate(values):
        while candidates and candidates[0] <= i-k: candidates.popleft()
        while candidates and values[candidates[-1]] <= value: candidates.pop()
        candidates.append(i)
        if i >= k-1: answer.append(values[candidates[0]])
    return answer''',
[([[4,1,3,5,2],3],[4,5,5]),([[2,2],1],[2,2]),([[-3,-1,-2],2],[-1,-1])],'Store useful candidate indices in decreasing value order.','O(n) time, O(k) auxiliary space plus output','Medium')

T='05 Dictionaries and sets'
add(T,'word-count','Whitespace word counts','Split text on whitespace and return a dictionary mapping each case-sensitive word to its occurrence count. Punctuation stays attached to a word.',
'''def solve(text):
    from collections import Counter
    return dict(Counter(text.split()))''',
[(['tea tea coffee'],{'tea':2,'coffee':1}),([''],{}),(['Hi hi'],{'Hi':1,'hi':1})],'Use words as keys.','O(n) time, O(n) space in the worst case')
add(T,'invert-groups','Group keys by value','Given a dictionary whose values are strings, return a dictionary mapping each value to the sorted list of original keys. Original keys are strings.',
'''def solve(mapping):
    result = {}
    for key, value in mapping.items(): result.setdefault(value, []).append(key)
    return {value: sorted(keys) for value, keys in result.items()}''',
[([{'b':'x','a':'x','c':'y'}],{'x':['a','b'],'y':['c']}),([{}],{})],'A value may correspond to several keys.','O(n log n) time worst case, O(n) space')
add(T,'merge-counts','Combine inventory counts','Given two dictionaries of string-to-integer counts, return their key union with counts added. Preserve keys whose resulting count is zero.',
'''def solve(first, second):
    result = dict(first)
    for key, value in second.items(): result[key] = result.get(key, 0) + value
    return result''',
[([{'a':4,'b':1},{'a':-4,'c':2}],{'a':0,'b':1,'c':2}),([{},{}],{})],'Start from a copy so input dictionaries stay unchanged.','O(n+m) expected time and space')
add(T,'set-report','Set operation report','Given integer lists a and b, return a dictionary with sorted unique values for union, intersection, and only_a.',
'''def solve(a, b):
    a, b = set(a), set(b)
    return {'union':sorted(a|b), 'intersection':sorted(a&b), 'only_a':sorted(a-b)}''',
[([[3,1,3],[2,3]],{'union':[1,2,3],'intersection':[3],'only_a':[1]}),([[],[]],{'union':[],'intersection':[],'only_a':[]})],'Convert inputs to sets before computing each operation.','O((n+m) log(n+m)) time, O(n+m) space')
add(T,'two-indices','Pair with a target sum','Scan values from left to right. Return [i,j] for the first index j that has a previous complement summing to target; use the earliest such i. If none exists, return [].',
'''def solve(values, target):
    earliest = {}
    for j, value in enumerate(values):
        if target-value in earliest: return [earliest[target-value],j]
        earliest.setdefault(value,j)
    return []''',
[([[8,3,6,5],11],[0,1]),([[4,4],8],[0,1]),([[1,2],9],[]),([[2,2,5],7],[0,2])],'Check for the complement before inserting the current value.','O(n) expected time and space')
add(T,'anagram-groups','Group character-equivalent words','Given words, group words having identical case-sensitive character counts. Preserve input order inside each group and order groups by their first encountered word.',
'''def solve(words):
    groups = {}
    for word in words: groups.setdefault(''.join(sorted(word)), []).append(word)
    return list(groups.values())''',
[([['arc','cat','car','act','dog']],[['arc','car'],['cat','act'],['dog']]),([[]],[]),([['','']],[['','']])],'Use a canonical character order as a grouping key.','O(sum(L log L)) time and O(total characters) space')
add(T,'top-frequency','Most frequent values','Return at most k distinct integers ordered by descending frequency, breaking ties by ascending numeric value. Assume k >= 0.',
'''def solve(values, k):
    from collections import Counter
    counts = Counter(values)
    return sorted(counts, key=lambda x: (-counts[x],x))[:k]''',
[([[5,2,5,2,7],2],[2,5]),([[9],0],[]),([[],3],[])],'Sort keys using both ranking criteria.','O(n+u log u) time, O(u) space')
add(T,'longest-consecutive','Longest consecutive-value run','Given unsorted integers, return the length of the longest run of consecutive distinct integer values. Duplicate values do not extend a run.',
'''def solve(values):
    seen, best = set(values), 0
    for start in seen:
        if start-1 not in seen:
            end = start
            while end in seen: end += 1
            best = max(best, end-start)
    return best''',
[([[8,3,5,4,4,10]],3),([[]],0),([[-1,0,1]],3)],'Only begin a walk at a value with no predecessor.','O(n) expected time and space','Medium')
add(T,'subarray-target-count','Count subarrays with a target sum','Return how many nonempty contiguous subarrays of values sum to target. Negative numbers and zeroes are allowed.',
'''def solve(values, target):
    counts, prefix, answer = {0:1}, 0, 0
    for value in values:
        prefix += value
        answer += counts.get(prefix-target,0)
        counts[prefix] = counts.get(prefix,0)+1
    return answer''',
[([[2,-1,2],3],1),([[0,0],0],3),([[1,-1,1],1],3),([[],0],0)],'Count earlier prefix sums differing from the current prefix by target.','O(n) expected time and space','Medium')
add(T,'first-repeat','First value repeated during a scan','Return the first integer encountered for a second time when scanning left to right, or None when all values are distinct.',
'''def solve(values):
    seen = set()
    for value in values:
        if value in seen: return value
        seen.add(value)
    return None''',
[([[5,8,3,8,5]],8),([[1,2]],None),([[]],None),([[0,0]],0)],'Stop when a value is already in the seen set.','O(n) expected time and space')

T='06 Python language practice'
add(T,'safe-integers','Parse integer text safely','Given a list of strings, apply Python int(text) to each. Return the parsed integer or None when conversion raises ValueError.',
'''def solve(texts):
    result = []
    for text in texts:
        try: result.append(int(text))
        except ValueError: result.append(None)
    return result''',
[([[' 12 ','x','-7','3.2']],[12,None,-7,None]),([[]],[])],'Catch only the expected conversion exception.','O(total input characters) time, O(n) output space')
add(T,'generator-squares','Squares from a generator','Create an inner generator yielding i*i for i in range(n), then return its yielded values as a list. Assume n >= 0.',
'''def solve(n):
    def squares():
        for i in range(n): yield i*i
    return list(squares())''',
[([5],[0,1,4,9,16]),([0],[])],'Use yield inside an inner function.','O(n) time and output space')
add(T,'closure','A closure accumulator','Use an inner function and nonlocal state to accumulate signed deltas starting at initial. Return each updated total.',
'''def solve(initial, deltas):
    total = initial
    def update(delta):
        nonlocal total
        total += delta
        return total
    return [update(delta) for delta in deltas]''',
[([10,[3,-4,2]],[13,9,11]),([5,[]],[])],'nonlocal lets an inner function modify an enclosing binding.','O(n) time and output space')
add(T,'decorator-counter','Count decorated calls','Create a decorator that increments a local counter whenever its wrapped function is called. Wrap a squaring function, call it for every value, and return {results: [...], calls: n}.',
'''def solve(values):
    calls = 0
    def counted(fn):
        def wrapper(*args, **kwargs):
            nonlocal calls
            calls += 1
            return fn(*args, **kwargs)
        return wrapper
    @counted
    def square(x): return x*x
    results = [square(x) for x in values]
    return {'results':results,'calls':calls}''',
[([[2,-3]],{'results':[4,9],'calls':2}),([[]],{'results':[],'calls':0})],'Keep counting state in the enclosing scope.','O(n) time and output space','Medium')
add(T,'bank-class','Account class exercise','Implement an inner Account class starting at balance 0. For each [operation, amount], deposit adds a nonnegative amount; withdraw subtracts it only if funds suffice. Return {balance: final, accepted: list of booleans}. Operations are deposit or withdraw.',
'''def solve(operations):
    class Account:
        def __init__(self): self.balance = 0
        def apply(self, operation, amount):
            if operation == 'deposit':
                self.balance += amount
                return True
            if amount > self.balance: return False
            self.balance -= amount
            return True
    account = Account()
    accepted = [account.apply(operation,amount) for operation,amount in operations]
    return {'balance':account.balance,'accepted':accepted}''',
[([[['deposit',12],['withdraw',5],['withdraw',10]]],{'balance':7,'accepted':[True,True,False]}),([[]],{'balance':0,'accepted':[]})],'Store balance on the instance and check before subtracting.','O(n) time and output space')
add(T,'json-total','Read JSON order totals','Given a valid JSON array of objects with integer quantity and integer price fields, parse it and return the sum of quantity*price. Counts and prices are nonnegative.',
'''def solve(text):
    import json
    return sum(row['quantity'] * row['price'] for row in json.loads(text))''',
[(['[{"quantity":3,"price":7},{"quantity":2,"price":4}]'],29),(['[]'],0)],'Parse once and compute each row subtotal.','O(input length) time and space')
add(T,'csv-total','Read a CSV score column','Given valid CSV text with a header containing score, return the sum of the integer score field across all data rows. Use the csv module so quoted commas are handled.',
'''def solve(text):
    import csv
    import io
    return sum(int(row['score']) for row in csv.DictReader(io.StringIO(text)))''',
[(['name,score\n"Rao, A",8\nMina,11\n'],19),(['name,score\n'],0)],'DictReader exposes fields by their header names.','O(input length) time and space')
add(T,'date-gap','Calendar day difference','Given two valid ISO dates YYYY-MM-DD, return signed days from first to second using the datetime standard library.',
'''def solve(first, second):
    from datetime import date
    return (date.fromisoformat(second)-date.fromisoformat(first)).days''',
[(['2028-02-28','2028-03-01'],2),(['2026-11-03','2026-11-01'],-2),(['2026-01-01','2026-01-01'],0)],'Subtract date objects instead of estimating month lengths.','O(1) time and space for fixed-size date inputs')
add(T,'regex-integers','Find signed ASCII integers','Return all signed or unsigned ASCII integer substrings found left to right. A sign immediately before a digit belongs to that integer. Use a regular expression; decimal points simply separate matches.',
'''def solve(text):
    import re
    return [int(value) for value in re.findall(r'[+-]?[0-9]+',text)]''',
[(['x=-12 y=+7 z=003'],[-12,7,3]),(['3.5'],[3,5]),(['none'],[])],'A sign is optional; at least one ASCII digit is required.','O(n) time and output space')
add(T,'stable-record-sort','Sort records with a key','Given objects containing name and integer score, return them in descending score order, preserving original order for equal scores.',
'''def solve(records):
    return sorted(records, key=lambda row: -row['score'])''',
[([[{'name':'N','score':7},{'name':'M','score':9},{'name':'P','score':7}]],[{'name':'M','score':9},{'name':'N','score':7},{'name':'P','score':7}]),([[]],[])],'Python sorting is stable.','O(n log n) time, O(n) space')

T='07 Searching and sorting'
add(T,'lower-bound','First position not below target','Given sorted nondecreasing integers and a target, return the first index whose value is >= target, or len(values) if no such index exists. Use binary search.',
'''def solve(values, target):
    low, high = 0, len(values)
    while low < high:
        middle = (low+high)//2
        if values[middle] < target: low = middle+1
        else: high = middle
    return low''',
[([[1,3,3,8],3],1),([[1,3],4],2),([[],5],0),([[2,2],1],0)],'Keep a half-open search interval.','O(log(n+1)) time, O(1) space')
add(T,'first-last','First and last target positions','Given a sorted nondecreasing list, return [first,last] for target. Return [-1,-1] when target is absent.',
'''def solve(values, target):
    from bisect import bisect_left, bisect_right
    left = bisect_left(values,target)
    if left == len(values) or values[left] != target: return [-1,-1]
    return [left,bisect_right(values,target)-1]''',
[([[1,4,4,4,9],4],[1,3]),([[1,2],3],[-1,-1]),([[],0],[-1,-1])],'Find both insertion boundaries.','O(log(n+1)) time, O(1) space')
add(T,'integer-sqrt','Floor square root','Given n >= 0, return the largest integer r satisfying r*r <= n. Use binary search without floating point.',
'''def solve(n):
    low, high = 0, n+1
    while low+1 < high:
        middle = (low+high)//2
        if middle*middle <= n: low = middle
        else: high = middle
    return low''',
[([35],5),([36],6),([0],0),([1],1)],'Maintain a feasible low and an infeasible high.','O(log(n+1)) big-integer comparisons and multiplications')
add(T,'rotated-search','Search a rotated unique list','An ascending list of distinct integers was cyclically rotated any number of positions. Return the index of target or -1. [] is allowed.',
'''def solve(values, target):
    low, high = 0, len(values)-1
    while low <= high:
        mid = (low+high)//2
        if values[mid] == target: return mid
        if values[low] <= values[mid]:
            if values[low] <= target < values[mid]: high = mid-1
            else: low = mid+1
        else:
            if values[mid] < target <= values[high]: low = mid+1
            else: high = mid-1
    return -1''',
[([[7,9,1,3,5],3],3),([[3],2],-1),([[],1],-1),([[1,2,3],1],0)],'At least one half of a unique rotated interval is sorted.','O(log(n+1)) time, O(1) space','Medium')
add(T,'insertion-sort','Insertion sort','Return the integers sorted ascending using insertion sort; leave the input list unchanged.',
'''def solve(values):
    result = list(values)
    for i in range(1,len(result)):
        value, j = result[i], i-1
        while j >= 0 and result[j] > value:
            result[j+1] = result[j]
            j -= 1
        result[j+1] = value
    return result''',
[([[5,-1,5,2]],[-1,2,5,5]),([[]],[]),([[1,2]],[1,2])],'Insert the next value into the sorted prefix.','O(n^2) worst-case time, O(n) copied output')
add(T,'merge-sort','Merge sort','Return a sorted copy of integer values using recursive merge sort.',
'''def solve(values):
    if len(values) <= 1: return list(values)
    mid = len(values)//2
    left, right = solve(values[:mid]), solve(values[mid:])
    result, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]: result.append(left[i]); i += 1
        else: result.append(right[j]); j += 1
    return result + left[i:] + right[j:]''',
[([[6,1,4,1]], [1,1,4,6]),([[]],[]),([[-1]],[-1])],'Sort halves, then merge with two pointers.','O(n log n) time, O(n) peak auxiliary space')
add(T,'partition-sign','Three-way sign partition','Return a list containing all negatives, then zeroes, then positives, preserving the original order within each group.',
'''def solve(values):
    return [x for x in values if x < 0]+[x for x in values if x == 0]+[x for x in values if x > 0]''',
[([[3,-1,0,-4,2,0]],[-1,-4,0,0,3,2]),([[]],[])],'Use stable filters for the three categories.','O(n) time and output space')
add(T,'kth-smallest','K-th smallest with a heap','Given 1 <= k <= len(values), return the k-th smallest integer counting duplicates. Use a heap of at most k elements.',
'''def solve(values, k):
    import heapq
    heap = []
    for value in values:
        if len(heap) < k: heapq.heappush(heap,-value)
        elif value < -heap[0]: heapq.heapreplace(heap,-value)
    return -heap[0]''',
[([[8,2,2,5],3],5),([[7],1],7),([[-4,-2,-8],2],-4)],'A size-k max-heap retains the k smallest values seen.','O(n log(k+1)) time, O(k) space','Medium')
add(T,'pair-distance','Closest sorted pair distance','Given at least two integers, return the minimum absolute difference between any two values, including duplicates.',
'''def solve(values):
    ordered = sorted(values)
    return min(ordered[i]-ordered[i-1] for i in range(1,len(ordered)))''',
[([[14,3,9,10]],1),([[4,4]],0),([[-8,-2,5]],6)],'A closest pair is adjacent after sorting.','O(n log n) time, O(n) space')
add(T,'minimum-capacity','Smallest ordered shipping capacity','Given positive package weights and days >= 1, find the smallest integer capacity that ships all packages in order using at most days days. A day ships a contiguous group; [] requires capacity 0.',
'''def solve(weights, days):
    if not weights: return 0
    low, high = max(weights), sum(weights)
    while low < high:
        capacity = (low+high)//2
        used, load = 1, 0
        for weight in weights:
            if load+weight > capacity: used += 1; load = 0
            load += weight
        if used <= days: high = capacity
        else: low = capacity+1
    return low''',
[([[3,2,4,1],2],5),([[5,1],5],5),([[3,2,4],1],9),([[],2],0)],'Feasibility changes monotonically as capacity increases.','O(n log(sum(weights)+1)) time, O(1) auxiliary space','Medium')

T='08 Stacks queues and linked lists'
add(T,'balanced-brackets','Balanced bracket text','Given text containing only ()[]{}, return whether all brackets close in the correct nesting order. Empty text is balanced.',
'''def solve(text):
    stack, pairs = [], {')':'(',']':'[','}':'{'}
    for c in text:
        if c in '([{': stack.append(c)
        elif not stack or stack.pop() != pairs[c]: return False
    return not stack''',
[(['{[()]}'],True),(['([)]'],False),(['('],False),([''],True)],'The next closer must match the most recent opener.','O(n) time and space')
add(T,'next-greater','Next strictly greater value','For each integer, return the first strictly greater value to its right, or None if absent.',
'''def solve(values):
    stack, answer = [], [None]*len(values)
    for i, value in enumerate(values):
        while stack and values[stack[-1]] < value: answer[stack.pop()] = value
        stack.append(i)
    return answer''',
[([[3,1,3,4]],[4,3,4,None]),([[2,2]],[None,None]),([[]],[])],'Keep unresolved indices on a decreasing stack.','O(n) time and space')
add(T,'postfix','Postfix integer calculation','Evaluate valid postfix tokens using integer +, -, and *. Tokens form one expression; negative integer literals are allowed. Return its value.',
'''def solve(tokens):
    stack = []
    for token in tokens:
        if token in ('+','-','*'):
            right, left = stack.pop(), stack.pop()
            stack.append(left+right if token=='+' else left-right if token=='-' else left*right)
        else: stack.append(int(token))
    return stack[0]''',
[([['6','2','-','3','*']],12),([['-5','2','+']],-3),([['7']],7)],'Pop right operand before left operand.','O(n) stack operations, O(n) space')
add(T,'queue-two-stacks','Queue using two stacks','Process [push,value] and [pop] operations on a FIFO queue implemented with two stacks. Return every popped value; popping an empty queue yields None.',
'''def solve(operations):
    incoming, outgoing, result = [], [], []
    for operation in operations:
        if operation[0] == 'push': incoming.append(operation[1])
        else:
            if not outgoing:
                while incoming: outgoing.append(incoming.pop())
            result.append(outgoing.pop() if outgoing else None)
    return result''',
[([[['push',3],['push',8],['pop'],['push',2],['pop'],['pop'],['pop']]],[3,8,2,None]),([[]],[])],'Transfer only when the outgoing stack is empty.','O(n) total time, O(n) space')
add(T,'round-robin','Round-robin work schedule','Jobs are [name,positive duration] with unique string names. All arrive at time 0 in list order. Repeatedly run the front job for min(quantum, remaining), then requeue unfinished jobs. Return [name,completion_time] in completion order. quantum >= 1.',
'''def solve(jobs, quantum):
    from collections import deque
    pending, elapsed, result = deque((name,time) for name,time in jobs), 0, []
    while pending:
        name, remaining = pending.popleft()
        used = min(quantum,remaining)
        elapsed += used; remaining -= used
        if remaining: pending.append((name,remaining))
        else: result.append([name,elapsed])
    return result''',
[([[['A',4],['B',1]],2],[['B',3],['A',5]]),([[],3],[]),([[['X',2]],5],[['X',2]])],'A deque naturally moves unfinished jobs to the back.','O(sum(ceil(duration/quantum))) time, O(number of jobs) space')
add(T,'linked-reverse','Reverse a singly linked list','Build a singly linked list from values, reverse its next pointers iteratively, and return the reversed values as a list.',
'''def solve(values):
    class Node:
        def __init__(self, value, next=None): self.value, self.next = value, next
    head = None
    for value in reversed(values): head = Node(value,head)
    previous = None
    while head:
        following = head.next
        head.next = previous
        previous, head = head, following
    answer = []
    while previous:
        answer.append(previous.value); previous = previous.next
    return answer''',
[([[2,5,9]],[9,5,2]),([[]],[]),([[0]],[0])],'Save the next pointer before redirecting it.','O(n) time, O(n) nodes and returned output')
add(T,'linked-middle','Second middle node','Build a singly linked list and find its middle using slow and fast pointers. For even lengths return the later middle value. [] returns None.',
'''def solve(values):
    class Node:
        def __init__(self, value, next=None): self.value,self.next=value,next
    head = None
    for value in reversed(values): head = Node(value,head)
    slow = fast = head
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
    return slow.value if slow else None''',
[([[7,8,9,10]],9),([[1,2,3]],2),([[]],None),([[5]],5)],'Move one pointer twice as quickly.','O(n) time, O(n) allocated nodes')
add(T,'linked-remove','Remove an indexed linked node','Build a singly linked list and remove its zero-based index-th node by changing pointers. If index is negative or outside the list, leave it unchanged. Return remaining values.',
'''def solve(values, index):
    class Node:
        def __init__(self, value, next=None): self.value,self.next=value,next
    dummy = Node(None)
    tail = dummy
    for value in values: tail.next=Node(value); tail=tail.next
    previous = dummy
    if index >= 0:
        for _ in range(index):
            if previous.next is None: break
            previous = previous.next
        if previous.next: previous.next = previous.next.next
    result, node = [], dummy.next
    while node: result.append(node.value); node = node.next
    return result''',
[([[2,4,6],0],[4,6]),([[2,4,6],2],[2,4]),([[1],7],[1]),([[1],-1],[1])],'A dummy node makes removal of the head a regular pointer update.','O(n) time and allocated space')
add(T,'cycle-entry','Find a linked-list cycle entry','Build one node per value. Link the final node to entry when 0 <= entry < len(values); otherwise leave it terminal. Use Floyd\'s algorithm to return the cycle entry index, or -1 if acyclic. Values may repeat.',
'''def solve(values, entry):
    class Node:
        def __init__(self, value, index): self.value,self.index,self.next=value,index,None
    nodes = [Node(value,i) for i,value in enumerate(values)]
    for i in range(len(nodes)-1): nodes[i].next = nodes[i+1]
    if nodes and 0 <= entry < len(nodes): nodes[-1].next = nodes[entry]
    head = nodes[0] if nodes else None
    slow = fast = head
    while fast and fast.next:
        slow,fast=slow.next,fast.next.next
        if slow is fast:
            finder = head
            while finder is not slow: finder,slow=finder.next,slow.next
            return finder.index
    return -1''',
[([[8,8,2,5],1],1),([[1],0],0),([[1,2],-1],-1),([[],0],-1)],'After a meeting, restart one pointer at the head and advance both by one.','O(n) time and allocated nodes; O(1) extra detection state','Medium')
add(T,'lru-cache','Least-recently-used cache','Given nonnegative capacity, process [put,key,value] and [get,key]. Keys and values are integers. Return all get results, with None for misses. Successful get and put make a key most recent; evict the least recent when needed.',
'''def solve(capacity, operations):
    from collections import OrderedDict
    cache, results = OrderedDict(), []
    for operation in operations:
        kind, key = operation[:2]
        if kind == 'get':
            results.append(cache.get(key))
            if key in cache: cache.move_to_end(key)
        elif capacity:
            cache[key] = operation[2]; cache.move_to_end(key)
            if len(cache) > capacity: cache.popitem(last=False)
    return results''',
[([2,[['put',1,7],['put',2,8],['get',1],['put',3,9],['get',2],['get',3]]],[7,None,9]),([0,[['put',1,2],['get',1]]],[None])],'An ordered mapping tracks recency and supports endpoint eviction.','O(n) expected time, O(capacity) space plus output','Medium')

T='09 Binary trees'
TREE='Trees use nested [value,left,right] lists; an empty subtree is None. '
add(T,'tree-inorder','Binary tree inorder',TREE+'Return node values in left-root-right order.',
'''def solve(tree):
    if tree is None: return []
    return solve(tree[1])+[tree[0]]+solve(tree[2])''',
[([[5,[2,None,None],[9,[7,None,None],None]]],[2,5,7,9]),([None],[]),([[1,None,None]],[1])],'Visit the left subtree before the node.','O(n*h) worst-case list-copy work, O(n+h) peak space; h is height')
add(T,'tree-levels','Binary tree levels',TREE+'Return a list of levels from root downward, each in left-to-right order.',
'''def solve(tree):
    from collections import deque
    if tree is None: return []
    queue, result = deque([tree]), []
    while queue:
        level = []
        for _ in range(len(queue)):
            value,left,right = queue.popleft(); level.append(value)
            if left is not None: queue.append(left)
            if right is not None: queue.append(right)
        result.append(level)
    return result''',
[([[5,[2,None,None],[9,[7,None,None],None]]],[[5],[2,9],[7]]),([None],[])],'Process the current queue length as one level.','O(n) time and output space')
add(T,'tree-height','Height in nodes',TREE+'Return the number of nodes on a longest root-to-leaf path. The empty tree has height 0.',
'''def solve(tree):
    if tree is None: return 0
    return 1+max(solve(tree[1]),solve(tree[2]))''',
[([[4,[2,[1,None,None],None],None]],3),([None],0),([[9,None,None]],1)],'A node contributes one above its taller subtree.','O(n) time, O(h) recursion space')
add(T,'tree-balance','Height-balanced tree',TREE+'Return whether every node has left and right subtree heights differing by at most one.',
'''def solve(tree):
    def height(node):
        if node is None: return 0
        left = height(node[1])
        if left < 0: return -1
        right = height(node[2])
        if right < 0 or abs(left-right)>1: return -1
        return 1+max(left,right)
    return height(tree)>=0''',
[([[1,[2,None,None],[3,None,None]]],True),([[1,[2,[3,None,None],None],None]],False),([None],True)],'Return a failure sentinel along with subtree height.','O(n) time, O(h) recursion space','Medium')
add(T,'validate-bst','Strict binary search tree',TREE+'Values are integers. Return whether every left descendant is strictly smaller and every right descendant strictly larger than its ancestor; duplicates are invalid.',
'''def solve(tree):
    def valid(node, low, high):
        if node is None: return True
        value,left,right = node
        if low is not None and value <= low: return False
        if high is not None and value >= high: return False
        return valid(left,low,value) and valid(right,value,high)
    return valid(tree,None,None)''',
[([[5,[2,None,None],[9,[7,None,None],None]]],True),([[5,[2,None,[6,None,None]],None]],False),([[3,[3,None,None],None]],False),([None],True)],'Pass ancestor bounds down the recursion.','O(n) time, O(h) space','Medium')
add(T,'path-sum','Root-to-leaf total',TREE+'Given an integer target, return whether any root-to-leaf path sums to target. An empty tree has no qualifying path, even for target 0.',
'''def solve(tree, target):
    if tree is None: return False
    value,left,right=tree
    if left is None and right is None: return value==target
    return solve(left,target-value) or solve(right,target-value)''',
[([[4,[1,None,None],[3,None,None]],7],True),([[4,[1,None,None],None],4],False),([None,0],False)],'Only test completion at a leaf.','O(n) time, O(h) recursion space')

T='10 Graphs'
add(T,'bfs-distances','Unweighted graph distances','Given n vertices 0..n-1, undirected edges [u,v], and valid start, return shortest edge-count distances from start; unreachable vertices get -1. n >= 1.',
'''def solve(n, edges, start):
    from collections import deque
    graph=[[] for _ in range(n)]
    for u,v in edges: graph[u].append(v); graph[v].append(u)
    distance=[-1]*n; distance[start]=0; queue=deque([start])
    while queue:
        u=queue.popleft()
        for v in graph[u]:
            if distance[v]<0: distance[v]=distance[u]+1; queue.append(v)
    return distance''',
[([5,[[0,1],[1,2],[0,3]],0],[0,1,2,1,-1]),([1,[],0],[0])],'BFS discovers vertices in increasing distance.','O(V+E) time and space')
add(T,'components','Undirected connected components','Given n >= 0 vertices and undirected edges, return the number of connected components, including isolated vertices.',
'''def solve(n, edges):
    graph=[[] for _ in range(n)]
    for u,v in edges: graph[u].append(v); graph[v].append(u)
    seen, count=set(),0
    for start in range(n):
        if start in seen: continue
        count+=1; seen.add(start); stack=[start]
        while stack:
            for v in graph[stack.pop()]:
                if v not in seen: seen.add(v); stack.append(v)
    return count''',
[([5,[[0,1],[2,3]]],3),([0,[]],0),([3,[]],3)],'Start a traversal at each still-unseen vertex.','O(V+E) time and space')
add(T,'topological-order','Smallest available topological order','Given n >= 0 vertices and directed edges [before,after], return a topological order, always choosing the smallest currently available vertex. Return [] if a directed cycle exists.',
'''def solve(n, edges):
    import heapq
    graph=[[] for _ in range(n)]; degree=[0]*n
    for u,v in edges: graph[u].append(v); degree[v]+=1
    available=[u for u in range(n) if degree[u]==0]; heapq.heapify(available)
    order=[]
    while available:
        u=heapq.heappop(available); order.append(u)
        for v in graph[u]:
            degree[v]-=1
            if degree[v]==0: heapq.heappush(available,v)
    return order if len(order)==n else []''',
[([4,[[0,2],[1,2],[2,3]]],[0,1,2,3]),([2,[[0,1],[1,0]]],[]),([0,[]],[])],'Combine indegrees with a min-heap of ready vertices.','O(E+V log V) time, O(V+E) space','Medium')
add(T,'islands','Count four-neighbor islands','Given [] or a rectangular grid of 0 and 1 with nonempty rows, count connected groups of 1 using horizontal and vertical adjacency. Do not modify the grid.',
'''def solve(grid):
    if not grid: return 0
    rows,cols=len(grid),len(grid[0]); seen=set(); count=0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c]!=1 or (r,c) in seen: continue
            count+=1; seen.add((r,c)); stack=[(r,c)]
            while stack:
                x,y=stack.pop()
                for a,b in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
                    if 0<=a<rows and 0<=b<cols and grid[a][b]==1 and (a,b) not in seen:
                        seen.add((a,b)); stack.append((a,b))
    return count''',
[([[[1,0,1],[1,0,0],[0,1,1]]],3),([[[1,0],[0,1]]],2),([[]],0)],'Flood-fill each newly discovered land cell.','O(rows*columns) time and space','Medium')
add(T,'dijkstra','Nonnegative directed shortest paths','Given n >= 1 vertices, directed edges [u,v,nonnegative_weight], and valid start, return shortest path costs. Use None for unreachable vertices; zero-weight edges and parallel edges are allowed.',
'''def solve(n, edges, start):
    import heapq
    graph=[[] for _ in range(n)]
    for u,v,w in edges: graph[u].append((v,w))
    dist=[None]*n; dist[start]=0; heap=[(0,start)]
    while heap:
        cost,u=heapq.heappop(heap)
        if cost!=dist[u]: continue
        for v,w in graph[u]:
            candidate=cost+w
            if dist[v] is None or candidate<dist[v]:
                dist[v]=candidate; heapq.heappush(heap,(candidate,v))
    return dist''',
[([4,[[0,1,7],[0,2,2],[2,1,1]],0],[0,3,2,None]),([2,[[0,1,0]],0],[0,0]),([1,[],0],[0])],'Ignore heap entries that no longer match the best distance.','O((V+E) log(V+E+1)) time, O(V+E) space','Medium')
add(T,'bipartite','Two-color an undirected graph','Given n vertices and undirected edges, return whether vertices can be assigned two colors with opposite colors across every edge. Disconnected graphs and self-loops are allowed.',
'''def solve(n, edges):
    graph=[[] for _ in range(n)]
    for u,v in edges: graph[u].append(v); graph[v].append(u)
    color={}
    for start in range(n):
        if start in color: continue
        color[start]=0; stack=[start]
        while stack:
            u=stack.pop()
            for v in graph[u]:
                if v in color:
                    if color[v]==color[u]: return False
                else: color[v]=1-color[u]; stack.append(v)
    return True''',
[([3,[[0,1],[1,2],[2,0]]],False),([4,[[0,1],[2,3]]],True),([1,[[0,0]]],False),([0,[]],True)],'Every component needs its own initial color.','O(V+E) time and space')
add(T,'minimum-spanning','Minimum spanning tree cost','Given n >= 0 vertices and undirected weighted edges [u,v,w], return the minimum spanning tree cost or None if disconnected. Weights may be negative; n=0 or n=1 has cost 0.',
'''def solve(n, edges):
    if n<=1: return 0
    parent=list(range(n)); size=[1]*n
    def find(x):
        while parent[x]!=x: parent[x]=parent[parent[x]]; x=parent[x]
        return x
    cost,used=0,0
    for u,v,w in sorted(edges,key=lambda e:e[2]):
        a,b=find(u),find(v)
        if a==b: continue
        if size[a]<size[b]: a,b=b,a
        parent[b]=a; size[a]+=size[b]; cost+=w; used+=1
    return cost if used==n-1 else None''',
[([3,[[0,1,5],[1,2,2],[0,2,9]]],7),([3,[[0,1,1]]],None),([0,[]],0),([2,[[0,1,-3]]],-3)],'Sort edges and use disjoint sets to reject cycles.','O(E log E + V) time, O(V+E) space','Medium')

T='11 Dynamic programming'
add(T,'fibonacci','Fibonacci with constant state','Given n >= 0, return F(n), where F(0)=0, F(1)=1, and F(n)=F(n-1)+F(n-2).',
'''def solve(n):
    a,b=0,1
    for _ in range(n): a,b=b,a+b
    return a''',
[([0],0),([1],1),([12],144),([20],6765)],'Keep only the two preceding values.','O(n) additions, O(1) big-integer variables')
add(T,'stairs','One- or two-step staircase','Given n >= 0 stairs, return the number of ordered ways to reach the top using moves of 1 or 2. There is one empty way to climb 0 stairs.',
'''def solve(n):
    a,b=1,1
    for _ in range(n): a,b=b,a+b
    return a''',
[([0],1),([4],5),([5],8)],'Condition on the size of the final move.','O(n) additions, O(1) big-integer variables')
add(T,'coin-minimum','Fewest reusable coins','Given positive integer coin denominations and amount >= 0, return the fewest coins totaling amount. Each denomination may be reused; return -1 if impossible.',
'''def solve(coins, amount):
    dp=[0]+[amount+1]*amount
    for total in range(1,amount+1):
        for coin in coins:
            if coin<=total: dp[total]=min(dp[total],dp[total-coin]+1)
    return dp[amount] if dp[amount]<=amount else -1''',
[([[1,4,6],8],2),([[4],7],-1),([[],0],0),([[],2],-1)],'Store the best answer for every smaller total.','O(amount * number of coins) time, O(amount) space','Medium')
add(T,'knapsack','Zero-one knapsack','Items are [nonnegative weight, nonnegative value]. Given nonnegative integer capacity, return the greatest attainable value when each item may be selected at most once. Zero-weight items are allowed.',
'''def solve(items, capacity):
    dp=[0]*(capacity+1)
    for weight,value in items:
        for limit in range(capacity,weight-1,-1): dp[limit]=max(dp[limit],dp[limit-weight]+value)
    return dp[capacity]''',
[([[[2,6],[3,10],[4,12]],5],16),([[[0,5],[1,2]],0],5),([[],3],0)],'Update capacities backward so an item is not reused.','O(n*(capacity+1)) time, O(capacity+1) space','Medium')
add(T,'lcs-length','Longest common subsequence length','Given two strings, return the length of their longest common subsequence. A subsequence may skip characters while retaining order.',
'''def solve(first, second):
    dp=[0]*(len(second)+1)
    for a in first:
        row=[0]
        for j,b in enumerate(second): row.append(dp[j]+1 if a==b else max(dp[j+1],row[-1]))
        dp=row
    return dp[-1]''',
[(['stone','longest'],3),(['abc','ac'],2),(['','abc'],0),(['abc','xyz'],0)],'When final characters match, extend the previous diagonal.','O(n*m+n+m) time, O(m+1) space','Medium')
add(T,'edit-distance','Unit-cost edit distance','Return the minimum number of single-character insertions, deletions, and substitutions needed to transform first into second.',
'''def solve(first, second):
    dp=list(range(len(second)+1))
    for i,a in enumerate(first,1):
        row=[i]
        for j,b in enumerate(second,1):
            row.append(dp[j-1] if a==b else 1+min(dp[j-1],dp[j],row[-1]))
        dp=row
    return dp[-1]''',
[(['cat','cut'],1),(['','robot'],5),(['kitten','sitting'],3),(['same','same'],0)],'Choose among the three possible final edits.','O(n*m+n+m) time, O(m+1) space','Medium')
add(T,'lis-length','Strictly increasing subsequence length','Given integers, return the length of the longest strictly increasing subsequence. Equal values cannot extend it. Aim for O(n log n) time.',
'''def solve(values):
    from bisect import bisect_left
    tails=[]
    for value in values:
        i=bisect_left(tails,value)
        if i==len(tails): tails.append(value)
        else: tails[i]=value
    return len(tails)''',
[([[4,2,3,1,5]],3),([[7,7,7]],1),([[]],0),([[1,3,2,4]],3)],'For each length, keep the smallest possible ending value.','O(n log(n+1)) time, O(n) space','Medium')

T='12 Backtracking'
add(T,'subsets','All subsets of distinct integers','Given distinct integers, return every subset as a sorted list; return the outer list in lexicographic order. The empty subset is included.',
'''def solve(values):
    values=sorted(values); result=[]
    def visit(index,path):
        if index==len(values): result.append(path.copy()); return
        visit(index+1,path)
        path.append(values[index]); visit(index+1,path); path.pop()
    visit(0,[])
    return sorted(result)''',
[([[3,1]],[[],[1],[1,3],[3]]),([[]],[[]])],'Choose whether to include each value.','O(n^2*2^n) conservative bound including lexicographic sorting and output','Medium')
add(T,'permutations','Unique permutations','Given integers that may repeat, return all distinct permutations in lexicographic order. [] has one permutation, the empty list.',
'''def solve(values):
    values=sorted(values); used=[False]*len(values); result=[]
    def visit(path):
        if len(path)==len(values): result.append(path.copy()); return
        for i,value in enumerate(values):
            if used[i] or (i>0 and values[i]==values[i-1] and not used[i-1]): continue
            used[i]=True; path.append(value); visit(path); path.pop(); used[i]=False
    visit([])
    return result''',
[([[2,1,1]],[[1,1,2],[1,2,1],[2,1,1]]),([[]],[[]])],'At a depth, skip a repeated choice unless its predecessor is already used.','O(n*n!) worst-case time and output space','Medium')
add(T,'combination-total','Reusable combinations totaling a target','Given distinct positive candidate integers and target >= 0, return all nondecreasing combinations summing to target, in lexicographic order. Candidates may be reused. Target 0 has one empty combination.',
'''def solve(candidates, target):
    candidates=sorted(candidates); result=[]
    def visit(start,remaining,path):
        if remaining==0: result.append(path.copy()); return
        for i in range(start,len(candidates)):
            value=candidates[i]
            if value>remaining: break
            path.append(value); visit(i,remaining-value,path); path.pop()
    visit(0,target,[])
    return result''',
[([[2,3,5],7],[[2,2,3],[2,5]]),([[4],3],[]),([[1],0],[[]])],'Restrict the next index to avoid generating different orders of the same combination.','Exponential time/output in target; O(target/min_candidate) recursion depth when nonempty','Medium')
add(T,'parentheses','Balanced parenthesis strings','Given n >= 0 pairs, return all balanced parenthesis strings in lexicographic order. For n=0 return [""].',
'''def solve(n):
    result=[]
    def visit(text,opened,closed):
        if closed==n: result.append(text); return
        if opened<n: visit(text+'(',opened+1,closed)
        if closed<opened: visit(text+')',opened,closed+1)
    visit('',0,0)
    return result''',
[([2],['(())','()()']),([0],['']),([1],['()'])],'Never close more parentheses than have been opened.','O(n*C_n) time and output for n>0, where C_n is the nth Catalan number','Medium')
add(T,'queens-count','Count nonattacking queen boards','Given 0 <= n <= 10, count placements of n queens on an n-by-n board with exactly one queen per row and no shared columns or diagonals. The empty board has one placement.',
'''def solve(n):
    columns,down,up=set(),set(),set()
    def place(row):
        if row==n: return 1
        total=0
        for col in range(n):
            if col in columns or row-col in down or row+col in up: continue
            columns.add(col); down.add(row-col); up.add(row+col)
            total+=place(row+1)
            columns.remove(col); down.remove(row-col); up.remove(row+col)
        return total
    return place(0)''',
[([0],1),([1],1),([2],0),([4],2),([5],10)],'Track occupied columns and the two diagonal identifiers.','O(n*n!) conservative time bound, O(n) auxiliary space','Hard')

T='13 Pattern printing'
PATTERN='Return a list of output lines, rather than printing them. Preserve leading spaces and use no trailing spaces. n >= 0. '
add(T,'left-triangle','Growing left triangle',PATTERN+'For rows i=1..n, line i contains i consecutive stars.',
'''def solve(n):
    return ['*'*i for i in range(1,n+1)]''',
[([3],['*','**','***']),([0],[]),([1],['*'])],'The row number is the number of stars.','O(n^2) characters of time and output')
add(T,'descending-triangle','Shrinking left triangle',PATTERN+'Output n stars, then n-1, down to one star.',
'''def solve(n):
    return ['*'*i for i in range(n,0,-1)]''',
[([3],['***','**','*']),([0],[])],'Count the row width downward.','O(n^2) characters of time and output')
add(T,'right-triangle','Right-aligned growing triangle',PATTERN+'Each line has width n: row i=1..n has n-i spaces followed by i stars.',
'''def solve(n):
    return [' '*(n-i)+'*'*i for i in range(1,n+1)]''',
[([3],['  *',' **','***']),([0],[]),([1],['*'])],'The spaces and stars together occupy n columns.','O(n^2) characters of time and output')
add(T,'centered-pyramid','Centered solid pyramid',PATTERN+'For i=1..n, output n-i spaces followed by 2*i-1 consecutive stars.',
'''def solve(n):
    return [' '*(n-i)+'*'*(2*i-1) for i in range(1,n+1)]''',
[([3],['  *',' ***','*****']),([0],[]),([1],['*'])],'The star count increases by two each row.','O(n^2) characters of time and output')
add(T,'inverted-pyramid','Inverted centered pyramid',PATTERN+'Output the centered solid pyramid rows in reverse order.',
'''def solve(n):
    return [' '*(n-i)+'*'*(2*i-1) for i in range(n,0,-1)]''',
[([3],['*****',' ***','  *']),([0],[])],'Reverse the row-size range.','O(n^2) characters of time and output')
add(T,'hollow-pyramid','Hollow centered pyramid',PATTERN+'Use the same outer shape as a solid centered pyramid; keep only its two sloping borders and its entire bottom row.',
'''def solve(n):
    result=[]
    for i in range(1,n+1):
        if i==n: line='*'*(2*i-1)
        elif i==1: line='*'
        else: line='*'+' '*(2*i-3)+'*'
        result.append(' '*(n-i)+line)
    return result''',
[([4],['   *','  * *',' *   *','*******']),([1],['*']),([0],[])],'Handle the tip and filled base separately.','O(n^2) characters of time and output')
add(T,'diamond','Solid star diamond',PATTERN+'Use row sizes 1..n followed by n-1..1. A size-i row has n-i leading spaces and 2*i-1 stars. n=0 returns [].',
'''def solve(n):
    sizes=list(range(1,n+1))+list(range(n-1,0,-1))
    return [' '*(n-i)+'*'*(2*i-1) for i in sizes]''',
[([3],['  *',' ***','*****',' ***','  *']),([1],['*']),([0],[])],'Use the widest row exactly once.','O(n^2) characters of time and output')
add(T,'hollow-diamond','Hollow star diamond',PATTERN+'Use diamond row sizes 1..n then n-1..1. A size-1 row has one star; other rows have two stars separated by 2*i-3 spaces. Prefix each row with n-i spaces.',
'''def solve(n):
    sizes=list(range(1,n+1))+list(range(n-1,0,-1))
    return [' '*(n-i)+('*' if i==1 else '*'+' '*(2*i-3)+'*') for i in sizes]''',
[([3],['  *',' * *','*   *',' * *','  *']),([0],[]),([1],['*'])],'Only the first and last star of each row survive.','O(n^2) characters of time and output')
add(T,'number-stair','Number staircase',PATTERN+'Row i=1..n contains integers 1 through i separated by single spaces.',
'''def solve(n):
    return [' '.join(str(j) for j in range(1,i+1)) for i in range(1,n+1)]''',
[([3],['1','1 2','1 2 3']),([0],[])],'Build tokens before joining with spaces.','O(n^2 log(n+1)) output characters conservatively')
add(T,'continuous-number-triangle','Continuous number triangle',PATTERN+'Fill rows of lengths 1 through n using consecutive positive integers beginning at 1. Separate numbers with one space.',
'''def solve(n):
    result=[]; value=1
    for width in range(1,n+1):
        result.append(' '.join(str(x) for x in range(value,value+width)))
        value+=width
    return result''',
[([3],['1','2 3','4 5 6']),([0],[]),([1],['1'])],'Keep the next unused number between rows.','O(n^2 log(n+1)) output characters conservatively')
add(T,'pascal-lines','Pascal coefficient rows',PATTERN+'Return the first n rows of Pascal\'s triangle as single-space-separated numbers, starting with row 1. No centering spaces.',
'''def solve(n):
    row=[1]; lines=[]
    for _ in range(n):
        lines.append(' '.join(map(str,row)))
        row=[1]+[row[i]+row[i+1] for i in range(len(row)-1)]+[1]
    return lines''',
[([4],['1','1 1','1 2 1','1 3 3 1']),([0],[]),([1],['1'])],'Adjacent coefficients add to form the next row.','O(n^2) big-integer additions; output character count grows faster')
add(T,'butterfly','Star butterfly',PATTERN+'Use sizes 1..n then n-1..1. A size-i row contains i stars, 2*(n-i) spaces, and i more stars. n=0 returns [].',
'''def solve(n):
    sizes=list(range(1,n+1))+list(range(n-1,0,-1))
    return ['*'*i+' '*(2*(n-i))+'*'*i for i in sizes]''',
[([3],['*    *','**  **','******','**  **','*    *']),([1],['**']),([0],[])],'The middle gap shrinks by two until the wings meet.','O(n^2) characters of time and output')
add(T,'hourglass','Solid star hourglass',PATTERN+'Use sizes n..1 followed by 2..n. A size-i row has n-i leading spaces and 2*i-1 stars. n=0 returns [].',
'''def solve(n):
    if n==0: return []
    sizes=list(range(n,0,-1))+list(range(2,n+1))
    return [' '*(n-i)+'*'*(2*i-1) for i in sizes]''',
[([3],['*****',' ***','  *',' ***','*****']),([0],[]),([1],['*'])],'The narrowest row appears only once.','O(n^2) characters of time and output')
add(T,'binary-triangle','Alternating binary triangle',PATTERN+'Row i uses zero-based row index i=0..n-1 and contains i+1 tokens. Token j is 1 when i+j is even and 0 otherwise. Separate tokens by one space.',
'''def solve(n):
    return [' '.join('1' if (i+j)%2==0 else '0' for j in range(i+1)) for i in range(n)]''',
[([4],['1','0 1','1 0 1','0 1 0 1']),([0],[])],'Use the parity of row plus column.','O(n^2) characters of time and output')
add(T,'concentric-square','Concentric numbered square','Given 1 <= n <= 9, return a (2*n-1)-by-(2*n-1) square. Outer cells contain n, the next ring n-1, and the center 1. Separate values by one space; no leading or trailing spaces.',
'''def solve(n):
    width=2*n-1
    return [' '.join(str(n-min(r,c,width-1-r,width-1-c)) for c in range(width)) for r in range(width)]''',
[([3],['3 3 3 3 3','3 2 2 2 3','3 2 1 2 3','3 2 2 2 3','3 3 3 3 3']),([1],['1'])],'A cell\'s ring is its minimum distance to any border.','O(n^2) characters of time and output')

T='14 More star pattern families'
def mask_pattern(slug,title,rule,condition,example,shape='n',height='n',sample_n=3):
    code=f'''def solve(n):
    if n == 0: return []
    width = {shape}
    height = {height}
    return [''.join('*' if ({condition}) else ' ' for c in range(width)).rstrip() for r in range(height)]
'''
    add(T,slug,title,PATTERN+rule,code,[([sample_n],example),([0],[]),([1],['*'])],
        'Describe which row and column coordinates should contain a star.','O(n^2) characters of time and output')

mask_pattern('solid-square','Solid star square','Output n lines containing n consecutive stars.','True',['***','***','***'])
mask_pattern('hollow-square','Hollow star square','Output the border of an n-by-n square.','r in (0,height-1) or c in (0,width-1)',['***','* *','***'])
add(T,'solid-rectangle','Solid star rectangle','Given nonnegative rows and columns, return that many rows of columns stars. If either dimension is zero, return []. No trailing spaces.',
'''def solve(rows, columns):
    return ['*'*columns for _ in range(rows)] if rows and columns else []''',
[([2,4],['****','****']),([0,3],[]),([3,0],[])],'Repeat a fixed row.','O(rows*columns) output characters')
add(T,'hollow-rectangle','Hollow star rectangle','Given nonnegative rows and columns, return the rectangle border as a list of lines without trailing spaces. If either dimension is zero, return []. Thin rectangles are entirely filled.',
'''def solve(rows, columns):
    if not rows or not columns: return []
    return [''.join('*' if r in (0,rows-1) or c in (0,columns-1) else ' ' for c in range(columns)) for r in range(rows)]''',
[([3,5],['*****','*   *','*****']),([1,3],['***']),([3,1],['*','*','*']),([0,2],[])],'A border cell lies on an extreme row or column.','O(rows*columns) characters of time and output')
mask_pattern('hollow-left-triangle','Hollow growing left triangle','Row r=0..n-1 spans columns 0..r. Keep its left and sloping borders and fill the final row.','c <= r and (c==0 or c==r or r==n-1)',['*','**','***'])
# Replace the three-row example with a four-row case that exposes the hollow region.
Q[-1]['tests'][0]={'args':[4],'expected':['*','**','* *','****']}; Q[-1]['examples']=Q[-1]['tests'][:2]
mask_pattern('hollow-inverted-left','Hollow shrinking left triangle','The first row contains n stars. Later rows have width n-r and retain only their first and last stars.','c < n-r and (r==0 or c==0 or c==n-r-1)',['***','**','*'])
Q[-1]['tests'][0]={'args':[4],'expected':['****','* *','**','*']}; Q[-1]['examples']=Q[-1]['tests'][:2]
mask_pattern('hollow-right-triangle','Hollow growing right triangle','The shape is right-aligned in n columns. Keep its right and sloping borders; fill its final row.','c >= n-r-1 and (c==n-1 or c==n-r-1 or r==n-1)',['  *',' **','***'])
Q[-1]['tests'][0]={'args':[4],'expected':['   *','  **',' * *','****']}; Q[-1]['examples']=Q[-1]['tests'][:2]
mask_pattern('inverted-right-triangle','Solid shrinking right triangle','Row r=0..n-1 contains r leading spaces followed by n-r stars.','c >= r',['***',' **','  *'])
mask_pattern('hollow-inverted-right','Hollow shrinking right triangle','Start with a filled n-star row. Row r thereafter keeps stars at columns r and n-1.','r==0 or c==r or c==n-1',['***',' **','  *'])
Q[-1]['tests'][0]={'args':[4],'expected':['****',' * *','  **','   *']}; Q[-1]['examples']=Q[-1]['tests'][:2]
add(T,'slanted-rhombus','Solid slanted rhombus',PATTERN+'Row r=0..n-1 has n-1-r leading spaces followed by n stars.',
'''def solve(n):
    return [' '*(n-1-r)+'*'*n for r in range(n)]''',
[([3],['  ***',' ***','***']),([0],[]),([1],['*'])],'Keep the star width fixed while reducing the indentation.','O(n^2) output characters')
add(T,'hollow-rhombus','Hollow slanted rhombus',PATTERN+'Use n rows with n-1-r leading spaces. First and last rows contain n stars; other rows keep only the first and last star of the n-column body.',
'''def solve(n):
    return [' '*(n-1-r)+('*'*n if r in (0,n-1) or n<2 else '*'+' '*(n-2)+'*') for r in range(n)]''',
[([3],['  ***',' * *','***']),([0],[]),([1],['*'])],'Construct the body separately from its indentation.','O(n^2) output characters')
add(T,'reverse-slanted-rhombus','Oppositely slanted rhombus',PATTERN+'Row r=0..n-1 has r leading spaces followed by n stars.',
'''def solve(n):
    return [' '*r+'*'*n for r in range(n)]''',
[([3],['***',' ***','  ***']),([0],[]),([1],['*'])],'Increase the indentation by one each row.','O(n^2) output characters')
add(T,'hollow-hourglass','Hollow star hourglass',PATTERN+'Use size sequence n..1,2..n. Prefix a size-i line with n-i spaces; fill size-n lines, use one star for size 1, and keep two boundary stars for all others.',
'''def solve(n):
    if not n: return []
    sizes=list(range(n,0,-1))+list(range(2,n+1))
    return [' '*(n-i)+('*'*(2*i-1) if i==n else '*' if i==1 else '*'+' '*(2*i-3)+'*') for i in sizes]''',
[([3],['*****',' * *','  *',' * *','*****']),([0],[]),([1],['*'])],'Separate the filled rims, narrow center, and hollow sides.','O(n^2) output characters')
mask_pattern('plus-sign','Plus sign','Use a square of side 2*n-1. Fill its central row and column.','r==n-1 or c==n-1',['  *','  *','*****','  *','  *'],shape='2*n-1',height='2*n-1')
mask_pattern('x-sign','X sign','Use an n-by-n square and place stars on both diagonals.','r==c or r+c==n-1',['* *',' *','* *'])
mask_pattern('main-diagonal','Descending diagonal','Use n rows, putting one star at column r of row r.','r==c',['*',' *','  *'])
mask_pattern('other-diagonal','Ascending diagonal','Use n rows, putting one star at column n-1-r of row r.','r+c==n-1',['  *',' *','*'])
mask_pattern('letter-z','Block letter Z','Fill the first and last rows of an n-by-n grid and its upper-right to lower-left diagonal.','r in (0,n-1) or r+c==n-1',['***',' *','***'])
mask_pattern('letter-n','Block letter N','In an n-by-n grid, fill both vertical sides and the upper-left to lower-right diagonal.','c in (0,n-1) or r==c',['* *','***','* *'])
mask_pattern('letter-h','Block letter H','In an n-by-n grid, fill both vertical sides and row n//2.','c in (0,n-1) or r==n//2',['* *','***','* *'])
mask_pattern('letter-i','Block letter I','In an n-by-n grid, fill the first and last rows and column n//2.','r in (0,n-1) or c==n//2',['***',' *','***'])
mask_pattern('letter-t','Block letter T','In an n-by-n grid, fill the first row and column n//2.','r==0 or c==n//2',['***',' *',' *'])
mask_pattern('letter-l','Block letter L','In an n-by-n grid, fill the first column and final row.','c==0 or r==n-1',['*','*','***'])
mask_pattern('letter-u','Block letter U','In an n-by-n grid, fill both vertical sides and the final row.','c in (0,n-1) or r==n-1',['* *','* *','***'])
mask_pattern('letter-v','Block letter V','Use n rows and 2*n-1 columns. Row r has stars at r and 2*n-2-r.','c==r or c==2*n-2-r',['*   *',' * *','  *'],shape='2*n-1')
mask_pattern('roof','Open-bottom triangular roof','Use n rows and 2*n-1 columns. Row r has stars at n-1-r and n-1+r; keep the bottom hollow.','c==n-1-r or c==n-1+r',['  *',' * *','*   *'],shape='2*n-1')
mask_pattern('letter-w','Block letter W','Use n rows and 4*n-3 columns. Row r has stars at r, 2*n-2-r, 2*n-2+r, and 4*n-4-r. Coincident positions are drawn once.','c in (r,2*n-2-r,2*n-2+r,4*n-4-r)',['*   *   *',' * * * *','  *   *'],shape='4*n-3')
mask_pattern('letter-m','Block letter M','Use n rows and 2*n-1 columns. Fill both vertical sides plus the two diagonals beginning at the top corners and converging toward the center.','c in (0,2*n-2,r,2*n-2-r)',['*   *','** **','* * *'],shape='2*n-1')
add(T,'solid-circle','Filled integer-grid circle','Given integer radius n >= 0, inspect coordinates x,y from -n through n. Draw a star when x*x+y*y <= n*n, otherwise a space. Return rows with trailing spaces removed. Radius 0 produces one star.',
'''def solve(n):
    return [''.join('*' if x*x+y*y<=n*n else ' ' for x in range(-n,n+1)).rstrip() for y in range(-n,n+1)]''',
[([2],['  *',' ***','*****',' ***','  *']),([0],['*']),([1],[' *','***',' *'])],'Test the squared distance instead of taking a square root.','O(n^2) time and output characters')
add(T,'hollow-circle','Boundary of an integer-grid circle','Given integer radius n >= 0, a cell is inside if x*x+y*y <= n*n. Draw an inside cell only when at least one of its four neighbors is outside. Inspect the bounding square -n..n, preserve leading spaces, and trim trailing spaces.',
'''def solve(n):
    def inside(x,y): return x*x+y*y<=n*n
    result=[]
    for y in range(-n,n+1):
        line=''
        for x in range(-n,n+1):
            boundary=inside(x,y) and any(not inside(a,b) for a,b in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)))
            line+='*' if boundary else ' '
        result.append(line.rstrip())
    return result''',
[([2],['  *',' * *','*   *',' * *','  *']),([0],['*']),([1],[' *','* *',' *'])],'A boundary cell has a neighboring position outside the disk.','O(n^2) time and output characters')
add(T,'half-diamond-left','Solid left half diamond',PATTERN+'Use widths 1..n,n-1..1, with no indentation and that many stars per row.',
'''def solve(n):
    return ['*'*i for i in list(range(1,n+1))+list(range(n-1,0,-1))]''',
[([3],['*','**','***','**','*']),([0],[]),([1],['*'])],'Join growing and shrinking widths.','O(n^2) output characters')
add(T,'hollow-half-diamond-left','Hollow left half diamond',PATTERN+'Use widths 1..n,n-1..1. Width 1 is one star; other widths have a star at each end with spaces between.',
'''def solve(n):
    sizes=list(range(1,n+1))+list(range(n-1,0,-1))
    return ['*' if i==1 else '*'+' '*(i-2)+'*' for i in sizes]''',
[([4],['*','**','* *','*  *','* *','**','*']),([0],[]),([1],['*'])],'Fill only each row\'s endpoints.','O(n^2) output characters')
add(T,'half-diamond-right','Solid right half diamond',PATTERN+'Use widths 1..n,n-1..1; right-align each row of stars in a field of width n.',
'''def solve(n):
    return [' '*(n-i)+'*'*i for i in list(range(1,n+1))+list(range(n-1,0,-1))]''',
[([3],['  *',' **','***',' **','  *']),([0],[]),([1],['*'])],'Indentation is n minus the current width.','O(n^2) output characters')
add(T,'hollow-half-diamond-right','Hollow right half diamond',PATTERN+'Use widths 1..n,n-1..1. Right-align each row in n columns and retain only its first and last star.',
'''def solve(n):
    sizes=list(range(1,n+1))+list(range(n-1,0,-1))
    return [' '*(n-i)+('*' if i==1 else '*'+' '*(i-2)+'*') for i in sizes]''',
[([3],['  *',' **','* *',' **','  *']),([0],[]),([1],['*'])],'Combine indentation with the hollow row body.','O(n^2) output characters')
mask_pattern('right-arrow','Right arrow outline','Use a square of side 2*n-1. Fill the central row; other rows have a star at column n-1+min(r,2*n-2-r).','r==n-1 or c==n-1+min(r,2*n-2-r)',['  *','   *','*****','   *','  *'],shape='2*n-1',height='2*n-1')
mask_pattern('left-arrow','Left arrow outline','Use a square of side 2*n-1. Fill the central row; other rows have a star at column n-1-min(r,2*n-2-r).','r==n-1 or c==n-1-min(r,2*n-2-r)',['  *',' *','*****',' *','  *'],shape='2*n-1',height='2*n-1')
add(T,'up-arrow','Filled upward arrow',PATTERN+'Draw n centered pyramid rows with star widths 1,3,...,2*n-1, then append n-1 shaft rows containing a single star in column n-1.',
'''def solve(n):
    return [' '*(n-i)+'*'*(2*i-1) for i in range(1,n+1)]+[' '*(n-1)+'*' for _ in range(max(0,n-1))]''',
[([3],['  *',' ***','*****','  *','  *']),([0],[]),([1],['*'])],'Add a narrow shaft after the triangular head.','O(n^2) output characters')
add(T,'down-arrow','Filled downward arrow',PATTERN+'Draw n-1 shaft rows with a star in column n-1, then an inverted centered pyramid with widths 2*n-1 down to 1.',
'''def solve(n):
    return [' '*(n-1)+'*' for _ in range(max(0,n-1))]+[' '*(n-i)+'*'*(2*i-1) for i in range(n,0,-1)]''',
[([3],['  *','  *','*****',' ***','  *']),([0],[]),([1],['*'])],'Draw the shaft before the inverted head.','O(n^2) output characters')
mask_pattern('checkerboard-stars','Star checkerboard','Use an n-by-n grid; draw a star exactly when row plus column is even. Trim each row on the right.','(r+c)%2==0',['* *',' *','* *'])
mask_pattern('eight-spoke-star','Eight-spoke star','Use a square of side 2*n-1. Fill both diagonals, the central row, and the central column.','r==c or r+c==width-1 or r==n-1 or c==n-1',['* * *',' ***','*****',' ***','* * *'],shape='2*n-1',height='2*n-1')

def finish():
    for name in ('originals','solutions','starter_files'):
        (OUT/name).mkdir(parents=True,exist_ok=True)
    markdown = ['# Original Python and DSA question bank\n', 'All exercises in this file are newly authored, independent practice material. CC0-1.0.\n', 'Return results from solve; no interactive input is needed. JSON null corresponds to Python None.\n']
    previous = None
    for q in Q:
        name = q['id'].lower()+'_'+q['slug']+'.py'
        q['solution_file'] = 'solutions/'+name
        q['starter_file'] = 'starter_files/'+name
        header = '# '+q['id']+' — '+q['title']+'\n# CC0-1.0: original study-pack exercise\n'
        (OUT/q['solution_file']).write_text(header+q['solution'],encoding='utf-8')
        (OUT/q['starter_file']).write_text(header+'# '+q['statement']+'\n\ndef '+q['signature']+':\n    raise NotImplementedError("Write your solution here")\n',encoding='utf-8')
        if q['topic'] != previous:
            markdown.append('\n## '+q['topic']+'\n')
            previous = q['topic']
        markdown.extend(['\n### '+q['id']+' · '+q['title']+'\n',q['statement']+'\n','Signature: `'+q['signature']+'`\n',
                         'Examples:\n```json\n'+json.dumps(q['examples'],ensure_ascii=False,indent=2)+'\n```\n',
                         'Hint: '+q['hint']+'\n','Reference complexity: '+q['complexity']+'\n'])
    (OUT/'originals'/'questions.md').write_text('\n'.join(markdown),encoding='utf-8')
    (OUT/'originals'/'questions.json').write_text(json.dumps(Q,ensure_ascii=False,indent=2),encoding='utf-8')
    (OUT/'originals'/'questions.jsonl').write_text('\n'.join(json.dumps(q,ensure_ascii=False) for q in Q)+'\n',encoding='utf-8')
    public_fields=['id','slug','title','topic','difficulty','language','statement','signature','hint','complexity','license','content_origin']
    with (OUT/'originals'/'questions.csv').open('w',encoding='utf-8-sig',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=public_fields,extrasaction='ignore')
        writer.writeheader(); writer.writerows(Q)
    print('Original questions:',len(Q),'Tests:',sum(len(q['tests']) for q in Q))

if __name__ == '__main__':
    finish()
