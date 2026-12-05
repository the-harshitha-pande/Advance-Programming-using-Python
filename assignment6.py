# APP Assignment - Solutions (Q1 to Q65)
# Questions with input() need typed input, so run each question separately

# Q1: Single Number
# Solves: finds the one element that appears only once (all others appear twice)
# Constraints:
# 1 <= nums.length <= 3 * 10^4
# -3 * 10^4 <= nums[i] <= 3 * 10^4
# Each element appears twice except one element which appears once
# Linear runtime and constant extra space
def singleNumber(nums):
    result = 0
    for n in nums:
        result ^= n
    return result
print(singleNumber([4, 1, 2, 1, 2]))

# Q2: Find Palindromes in a Given Range
# Solves: returns all palindrome numbers between m and n (inclusive)
# Constraints:
# 0 <= m <= n <= 10^6
def findPalindromes(m, n):
    return [i for i in range(m, n + 1) if str(i) == str(i)[::-1]]
print(findPalindromes(10, 50))

# Q3: Regular Expression Matching
# Solves: checks if the whole string s matches pattern p ('.' = any one char, '*' = zero or more of previous char)
# Constraints:
# 1 <= s.length <= 20
# 1 <= p.length <= 20
# s contains only lowercase English letters
# p contains only lowercase English letters, '.', and '*'
# Every '*' has a valid previous character to match
def isMatch(s, p):
    if not p:
        return not s
    first = bool(s) and p[0] in (s[0], '.')
    if len(p) >= 2 and p[1] == '*':
        return isMatch(s, p[2:]) or (first and isMatch(s[1:], p))
    return first and isMatch(s[1:], p[1:])
print(isMatch("abcd", ".*"))

# Q4: Decode Ways with Pattern Generation
# Solves: counts all ways to decode a digit string (1->A ... 26->Z) and prints every decoded string
# Constraints:
# 1 <= s.length <= 100
# s contains only digits
# Output fits in 32-bit integer
# No segment starts with '0'
# Valid numbers are 1 to 26 only
def decodeWays(s):
    result = []
    def solve(i, path):
        if i == len(s):
            result.append(path)
            return
        if s[i] == '0':
            return
        solve(i + 1, path + chr(64 + int(s[i])))
        if i + 1 < len(s) and 10 <= int(s[i:i + 2]) <= 26:
            solve(i + 2, path + chr(64 + int(s[i:i + 2])))
    solve(0, "")
    return result
ways = decodeWays("226")
print("Total Ways:", len(ways))
print("Decoded Strings:")
if ways:
    for w in ways:
        print(w)
else:
    print("None")

# Q5: Balanced Binary Tree
# Solves: checks if a binary tree is height-balanced (left and right heights differ by at most 1 at every node)
# Constraints:
# The number of nodes is in the range [0, 5000]
# -10^4 <= Node.val <= 10^4
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
def build(arr):
    if not arr:
        return None
    root = TreeNode(arr[0])
    queue = [root]
    i = 1
    while queue and i < len(arr):
        node = queue.pop(0)
        if i < len(arr) and arr[i] is not None:
            node.left = TreeNode(arr[i])
            queue.append(node.left)
        i += 1
        if i < len(arr) and arr[i] is not None:
            node.right = TreeNode(arr[i])
            queue.append(node.right)
        i += 1
    return root
def height(node):
    if not node:
        return 0
    l = height(node.left)
    r = height(node.right)
    if l == -1 or r == -1 or abs(l - r) > 1:
        return -1
    return max(l, r) + 1
def isBalanced(root):
    return height(root) != -1
print(isBalanced(build([3, 9, 20, None, None, 15, 7])))

# Q6: Reverse Integer
# Solves: reverses the digits of a 32-bit integer, returns 0 if the result goes outside the 32-bit range
# Constraints:
# -2^31 <= x <= 2^31 - 1
# No 64-bit integers allowed
def reverse(x):
    sign = -1 if x < 0 else 1
    x = abs(x)
    limit = 2 ** 31 - 1 if sign == 1 else 2 ** 31
    rev = 0
    while x > 0:
        digit = x % 10
        x //= 10
        if rev > (limit - digit) // 10:
            return 0
        rev = rev * 10 + digit
    return sign * rev
print(reverse(-123))

# Q7: Minimize Maximum Consecutive Zeros with Construction
# Solves: lists all binary strings of length L with K ones, finds each longest zero block, and the arrangement(s) with the smallest longest zero block
# Constraints:
# 1 <= L <= 15
# 0 <= K <= L
from itertools import combinations
L, K = map(int, input("Enter L K: ").split())
strings = []
for pos in combinations(range(L), K):
    s = ['0'] * L
    for p in pos:
        s[p] = '1'
    strings.append(''.join(s))
def maxZeros(s):
    return max(len(z) for z in s.split('1'))
print("Possible Strings:")
for s in strings:
    print(s, "→ max zeros =", maxZeros(s))
smallest = min(maxZeros(s) for s in strings)
best = [s for s in strings if maxZeros(s) == smallest]
print("Optimal Arrangement(s):", ", ".join(best))
print("Minimum Longest Zero Block:", smallest)

# Q8: Merge Triplets to Form Target Triplet
# Solves: checks if the target triplet can be formed by taking element-wise max of some triplets
# Constraints:
# 1 <= triplets.length <= 10^5
# triplets[i].length == target.length == 3
# 1 <= ai, bi, ci, x, y, z <= 1000
def mergeTriplets(triplets, target):
    good = [0, 0, 0]
    for t in triplets:
        if t[0] <= target[0] and t[1] <= target[1] and t[2] <= target[2]:
            for i in range(3):
                good[i] = max(good[i], t[i])
    return good == target
print(mergeTriplets([[2, 5, 3], [1, 8, 4], [1, 7, 5]], [2, 7, 5]))

# Q9: Palindromic Substrings with Pattern Listing
# Solves: counts and prints all palindromic substrings (duplicates at different positions counted separately)
# Constraints:
# 1 <= s.length <= 1000
# s consists only of lowercase English letters
def palindromicSubstrings(s):
    result = []
    for length in range(1, len(s) + 1):
        for i in range(len(s) - length + 1):
            sub = s[i:i + length]
            if sub == sub[::-1]:
                result.append(sub)
    return result
found = palindromicSubstrings("ababa")
print("Total Count:", len(found))
print("Palindromic Substrings:")
for sub in found:
    print(sub)

# Q10: Kth Smallest Element in a BST
# Solves: returns the kth smallest value in a binary search tree (inorder traversal gives sorted order)
# Constraints:
# The number of nodes is n
# 1 <= k <= n <= 10^4
# 0 <= Node.val <= 10^4
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
def build(arr):
    if not arr:
        return None
    root = TreeNode(arr[0])
    queue = [root]
    i = 1
    while queue and i < len(arr):
        node = queue.pop(0)
        if i < len(arr) and arr[i] is not None:
            node.left = TreeNode(arr[i])
            queue.append(node.left)
        i += 1
        if i < len(arr) and arr[i] is not None:
            node.right = TreeNode(arr[i])
            queue.append(node.right)
        i += 1
    return root
def kthSmallest(root, k):
    values = []
    def inorder(node):
        if not node:
            return
        inorder(node.left)
        values.append(node.val)
        inorder(node.right)
    inorder(root)
    return values[k - 1]
print(kthSmallest(build([8, 3, 10, 1, 6, None, 14, None, None, 4, 7, 13]), 5))

# Q11: Missing Number
# Solves: finds the one number missing from the range [0, n]
# Constraints:
# n == nums.length
# 1 <= n <= 10^4
# 0 <= nums[i] <= n
# All numbers of nums are unique
def missingNumber(nums):
    n = len(nums)
    return n * (n + 1) // 2 - sum(nums)
print(missingNumber([3, 0, 1]))

# Q12: Coin Change
# Solves: finds the fewest coins needed to make the amount, or -1 if impossible
# Constraints:
# 1 <= coins.length <= 12
# 1 <= coins[i] <= 2^31 - 1
# 0 <= amount <= 10^4
def coinChange(coins, amount):
    dp = [0] + [amount + 1] * amount
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a:
                dp[a] = min(dp[a], dp[a - c] + 1)
    return dp[amount] if dp[amount] <= amount else -1
print(coinChange([1, 2, 5], 11))

# Q13: Cheapest Flights Within K Stops
# Solves: finds the cheapest price from src to dst using at most k stops, or -1 if no route
# Constraints:
# 2 <= n <= 100
# 0 <= flights.length <= n * (n - 1) / 2
# flights[i].length == 3
# 0 <= fromi, toi < n
# fromi != toi
# 1 <= pricei <= 10^4
# No multiple flights between two cities
# 0 <= src, dst, k < n
# src != dst
def findCheapestPrice(n, flights, src, dst, k):
    prices = [float('inf')] * n
    prices[src] = 0
    for _ in range(k + 1):
        temp = prices[:]
        for u, v, w in flights:
            if prices[u] + w < temp[v]:
                temp[v] = prices[u] + w
        prices = temp
    return -1 if prices[dst] == float('inf') else prices[dst]
print(findCheapestPrice(4, [[0, 1, 100], [1, 2, 100], [2, 0, 100], [1, 3, 600], [2, 3, 200]], 0, 3, 1))

# Q14: Merge k Sorted Lists
# Solves: merges k sorted linked lists into one sorted linked list
# Constraints:
# k == lists.length
# 0 <= k <= 10^4
# 0 <= lists[i].length <= 500
# -10^4 <= lists[i][j] <= 10^4
# lists[i] is sorted in ascending order
# The sum of lists[i].length will not exceed 10^4
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
def makeList(arr):
    dummy = ListNode()
    cur = dummy
    for v in arr:
        cur.next = ListNode(v)
        cur = cur.next
    return dummy.next
def mergeKLists(lists):
    values = []
    for node in lists:
        while node:
            values.append(node.val)
            node = node.next
    return makeList(sorted(values))
result = mergeKLists([makeList([1, 4, 5]), makeList([1, 3, 4]), makeList([2, 6])])
output = []
while result:
    output.append(result.val)
    result = result.next
print(output)

# Q15: Reverse Bits
# Solves: reverses the bits of a 32-bit integer
# Constraints:
# 0 <= n <= 2^31 - 2
# n is even
def reverseBits(n):
    result = 0
    for i in range(32):
        result = (result << 1) | (n & 1)
        n >>= 1
    return result
print(reverseBits(43261596))

# Q16: Separate Letters and Numbers from a String
# Solves: splits a string into [all letters, all digits] keeping the original order
# Constraints:
# 1 <= length of string <= 10^5
# String contains only lowercase English letters and digits (0-9)
def separate(s):
    letters = ''.join(c for c in s if c.isalpha())
    digits = ''.join(c for c in s if c.isdigit())
    return [letters, digits]
print(separate("a1b2c3d4"))

# Q17: Merge Intervals
# Solves: merges all overlapping intervals into non-overlapping intervals
# Constraints:
# 1 <= intervals.length <= 10^4
# intervals[i].length == 2
# 0 <= starti <= endi <= 10^4
def merge(intervals):
    intervals.sort()
    merged = [intervals[0]]
    for start, end in intervals[1:]:
        if start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged
print(merge([[1, 3], [2, 6], [8, 10], [15, 18]]))

# Q18: Maximum Product Subarray
# Solves: finds the contiguous subarray with the largest product
# Constraints:
# 1 <= nums.length <= 2 * 10^4
# -10 <= nums[i] <= 10
# Product of any subarray fits in a 32-bit integer
def maxProduct(nums):
    cur_max = cur_min = result = nums[0]
    for n in nums[1:]:
        options = (n, cur_max * n, cur_min * n)
        cur_max = max(options)
        cur_min = min(options)
        result = max(result, cur_max)
    return result
print(maxProduct([2, 3, -2, 4]))

# Q19: Minimum Team Selection to Cover Required Skills
# Solves: picks the smallest set of candidates whose skills together cover all required skills
# Constraints:
# 1 <= number of required skills <= 16
# 1 <= N <= 60
# Each candidate has at least one skill
# Skills are strings
# There is at least one valid team
skills = input("Enter required skills: ").split()
n = int(input("Enter N: "))
people = [input("Enter candidate skills: ").split() for _ in range(n)]
index = {s: i for i, s in enumerate(skills)}
masks = []
for p in people:
    m = 0
    for s in p:
        if s in index:
            m |= 1 << index[s]
    masks.append(m)
full = (1 << len(skills)) - 1
dp = {0: []}
for i, m in enumerate(masks):
    for state, team in list(dp.items()):
        new = state | m
        if new not in dp or len(dp[new]) > len(team) + 1:
            dp[new] = team + [i]
print(*dp[full])

# Q20: Word Break with All Segmentations
# Solves: checks if string s can be split into dictionary words and prints every valid segmentation
# Constraints:
# 1 <= s.length <= 300
# 1 <= wordDict.length <= 1000
# 1 <= wordDict[i].length <= 20
# All words consist of lowercase English letters
# All dictionary words are unique
def wordBreak(s, wordDict):
    words = set(wordDict)
    result = []
    def solve(start, path):
        if start == len(s):
            result.append(" ".join(path))
            return
        for end in range(len(s), start, -1):
            if s[start:end] in words:
                solve(end, path + [s[start:end]])
    solve(0, [])
    return result
segments = wordBreak("catsanddog", ["cat", "cats", "and", "sand", "dog"])
print("Can Segment:", str(len(segments) > 0).lower())
print("Segmentations:")
if segments:
    for seg in segments:
        print(seg)
else:
    print("None")

# Q21: Number of 1 Bits
# Solves: counts the set bits (1s) in the binary form of n (Hamming weight)
# Constraints:
# 1 <= n <= 2^31 - 1
def hammingWeight(n):
    return bin(n).count('1')
print(hammingWeight(11))

# Q22: Midpoint of Line Segment
# Solves: finds the midpoint (mx, my) of the segment between two points
# Constraints:
# -10^4 <= x1, y1, x2, y2 <= 10^4
def midpoint(x1, y1, x2, y2):
    mx = (x1 + x2) / 2
    my = (y1 + y2) / 2
    return f"({mx:g},{my:g})"
print(midpoint(-2, 4, 2, 0))

# Q23: Sum of Cubes in a Given Range
# Solves: adds up the cubes of all integers from a to b (inclusive)
# Constraints:
# 1 <= a <= b <= 10^5
a, b = map(int, input("Enter a b: ").split())
print(sum(i ** 3 for i in range(a, b + 1)))

# Q24: Closest Pair of Points
# Solves: finds the minimum Euclidean distance between any two distinct points
# Constraints:
# 2 <= n <= 10^4
# -10^4 <= x, y <= 10^4
import math
def closestPair(points):
    points.sort()
    best = float('inf')
    for i in range(len(points)):
        for j in range(i + 1, len(points)):
            dx = points[j][0] - points[i][0]
            if dx * dx >= best:
                break
            d = dx * dx + (points[j][1] - points[i][1]) ** 2
            best = min(best, d)
    return math.sqrt(best)
print(closestPair([(1, 1), (2, 2), (5, 5)]))

# Q25: Count Trailing Zeros in Binary
# Solves: counts the zeros at the right end of the binary form of n (before the first 1)
# Constraints:
# Not given in the question (n is a positive integer)
def trailingZeros(n):
    count = 0
    while n > 0 and n % 2 == 0:
        count += 1
        n //= 2
    return count
print(trailingZeros(12))

# Q26: Sum of Unique Elements
# Solves: finds the elements that appear exactly once, prints them and their sum
# Constraints:
# Not given in the question
def uniqueElements(arr):
    return [x for x in arr if arr.count(x) == 1]
unique = uniqueElements([1, 3, 2, 3, 2, 4])
print("Unique Elements:", *unique if unique else ["None"])
print("Sum:", sum(unique))

# Q27: Invert Binary Tree
# Solves: swaps the left and right child of every node in a binary tree
# Constraints:
# The number of nodes is in the range [0, 100]
# -100 <= Node.val <= 100
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
def build(arr):
    if not arr:
        return None
    root = TreeNode(arr[0])
    queue = [root]
    i = 1
    while queue and i < len(arr):
        node = queue.pop(0)
        if i < len(arr) and arr[i] is not None:
            node.left = TreeNode(arr[i])
            queue.append(node.left)
        i += 1
        if i < len(arr) and arr[i] is not None:
            node.right = TreeNode(arr[i])
            queue.append(node.right)
        i += 1
    return root
def toList(root):
    result = []
    queue = [root]
    while queue:
        node = queue.pop(0)
        if node:
            result.append(node.val)
            queue.append(node.left)
            queue.append(node.right)
        else:
            result.append(None)
    while result and result[-1] is None:
        result.pop()
    return result
def invertTree(root):
    if root:
        root.left, root.right = invertTree(root.right), invertTree(root.left)
    return root
print(toList(invertTree(build([4, 2, 7, 1, 3, 6, 9]))))

# Q28: Valid Anagram
# Solves: checks if t is made by rearranging all the letters of s
# Constraints:
# 1 <= s.length, t.length <= 5 * 10^4
# Strings contain only lowercase English letters
def isAnagram(s, t):
    return sorted(s) == sorted(t)
print(isAnagram("anagram", "nagaram"))

# Q29: Happy Number
# Solves: checks if repeatedly summing the squares of digits ends at 1 (happy) or loops forever (not happy)
# Constraints:
# 1 <= n <= 2^31 - 1
def isHappy(n):
    seen = set()
    while n != 1 and n not in seen:
        seen.add(n)
        n = sum(int(d) ** 2 for d in str(n))
    return n == 1
print(isHappy(19))

# Q30: Set Matrix Zeroes
# Solves: if a cell is 0, sets its whole row and column to 0 (in place)
# Constraints:
# m == matrix.length
# n == matrix[0].length
# 1 <= m, n <= 200
# -2^31 <= matrix[i][j] <= 2^31 - 1
def setZeroes(matrix):
    rows = set()
    cols = set()
    for i in range(len(matrix)):
        for j in range(len(matrix[0])):
            if matrix[i][j] == 0:
                rows.add(i)
                cols.add(j)
    for i in range(len(matrix)):
        for j in range(len(matrix[0])):
            if i in rows or j in cols:
                matrix[i][j] = 0
matrix = [[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]]
setZeroes(matrix)
print(matrix)

# Q31: Card Probability Analysis
# Solves: finds probability of Ace, Face and Red cards, the most frequent of those, and the probability of a Black card
# Constraints:
# 1 <= N <= 10^5
# Valid cards from a standard deck
# Cards may repeat (sampling with replacement)
def cardProbability(cards):
    total = len(cards)
    counts = {"Ace": 0, "Face": 0, "Red": 0, "Black": 0}
    for card in cards:
        rank, suit = card[:-1], card[-1]
        if rank == "A":
            counts["Ace"] += 1
        if rank in ("J", "Q", "K"):
            counts["Face"] += 1
        if suit in ("H", "D"):
            counts["Red"] += 1
        else:
            counts["Black"] += 1
    print(f"P(Ace)={counts['Ace'] / total} P(Face)={counts['Face'] / total} P(Red)={counts['Red'] / total}")
    print("Most Frequent Category:", max(("Ace", "Face", "Red"), key=counts.get))
    print(f"P(Black)={counts['Black'] / total}")
cardProbability(["AH", "10D", "KC", "QS", "2H", "JD", "7C", "KH"])

# Q32: Toggle K-th Bit
# Solves: flips the k-th bit of n using XOR
# Constraints:
# Not given in the question
def toggleBit(n, k):
    return n ^ (1 << k)
print(toggleBit(5, 1))

# Q33: Plus One
# Solves: adds one to a large number stored as an array of digits
# Constraints:
# 1 <= digits.length <= 100
# 0 <= digits[i] <= 9
# digits do not contain any leading 0's
def plusOne(digits):
    for i in range(len(digits) - 1, -1, -1):
        if digits[i] < 9:
            digits[i] += 1
            return digits
        digits[i] = 0
    return [1] + digits
print(plusOne([9]))

# Q34: String Transformation with Given Substring
# Solves: replaces each letter of the given substring with the previous letter of the alphabet ('a' becomes 'z')
# Constraints:
# 1 <= length of s <= 10^5
# sub is a valid substring of s
# s contains only lowercase English letters
def transform(s, sub):
    start = s.find(sub)
    changed = ''.join(chr((ord(c) - 97 - 1) % 26 + 97) for c in sub)
    return s[:start] + changed + s[start + len(sub):]
print(transform("hackerrank", "hack"))

# Q35: Trapping Rain Water
# Solves: finds how much rain water is trapped between bars, using water = min(left max, right max) - height
# Constraints:
# n == height.length
# 1 <= n <= 2 * 10^4
# 0 <= height[i] <= 10^5
def trap(height):
    n = len(height)
    left_max = [0] * n
    right_max = [0] * n
    left_max[0] = height[0]
    for i in range(1, n):
        left_max[i] = max(left_max[i - 1], height[i])
    right_max[n - 1] = height[n - 1]
    for i in range(n - 2, -1, -1):
        right_max[i] = max(right_max[i + 1], height[i])
    total = 0
    for i in range(n):
        total += min(left_max[i], right_max[i]) - height[i]
    return total
print(trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]))

# Q36: Generate Parentheses
# Solves: generates all combinations of well-formed parentheses for n pairs
# Constraints:
# 1 <= n <= 8
def generateParenthesis(n):
    result = []
    def build(current, open_count, close_count):
        if len(current) == 2 * n:
            result.append(current)
            return
        if open_count < n:
            build(current + "(", open_count + 1, close_count)
        if close_count < open_count:
            build(current + ")", open_count, close_count + 1)
    build("", 0, 0)
    return result
print(generateParenthesis(3))

# Q37: Spiral Matrix
# Solves: returns all elements of a matrix in spiral order
# Constraints:
# m == matrix.length
# n == matrix[i].length
# 1 <= m, n <= 10
# -100 <= matrix[i][j] <= 100
def spiralOrder(matrix):
    result = []
    while matrix:
        result += matrix.pop(0)
        matrix = [list(row) for row in zip(*matrix)][::-1]
    return result
print(spiralOrder([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]))

# Q38: Container With Most Water
# Solves: finds two lines that hold the most water, area = (right - left) * min(height[left], height[right])
# Constraints:
# 2 <= n <= 10^5
# 0 <= height[i] <= 10^4
def maxArea(height):
    left, right = 0, len(height) - 1
    best = 0
    while left < right:
        best = max(best, (right - left) * min(height[left], height[right]))
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1
    return best
print(maxArea([1, 8, 6, 2, 5, 4, 8, 3, 7]))

# Q39: Matrix Chain Multiplication
# Solves: finds the minimum scalar multiplications to multiply a chain of matrices, with the best bracket order and steps
# Constraints:
# 1 <= n <= 100
# Matrix dimensions are positive integers
def matrixChain(p):
    n = len(p) - 1
    dp = [[0] * (n + 1) for _ in range(n + 1)]
    split = [[0] * (n + 1) for _ in range(n + 1)]
    for length in range(2, n + 1):
        for i in range(1, n - length + 2):
            j = i + length - 1
            dp[i][j] = float('inf')
            for k in range(i, j):
                cost = dp[i][k] + dp[k + 1][j] + p[i - 1] * p[k] * p[j]
                if cost < dp[i][j]:
                    dp[i][j] = cost
                    split[i][j] = k
    steps = []
    def build(i, j):
        if i == j:
            return "A" + str(i)
        k = split[i][j]
        left = build(i, k)
        right = build(k + 1, j)
        steps.append((left, right, p[i - 1] * p[k] * p[j]))
        return "(" + left + " × " + right + ")"
    order = build(1, n)
    return dp[1][n], steps, order
cost, steps, order = matrixChain([40, 20, 30, 10, 30])
print("Minimum Cost:", cost)
print("Optimal Parenthesization:", order)
print("Multiplication Sequence:")
for i, (left, right, c) in enumerate(steps, 1):
    print(f"Step {i}: {left} × {right} → cost = {c}")
print("Total Cost:", cost)

# Q40: Validate and Complete a 9x9 Sudoku Board
# Solves: checks if the filled cells follow Sudoku rules, then fills all empty cells ('.') and prints the board
# Constraints:
# board.length == 9
# board[i].length == 9
# board[i][j] is '1'-'9' or '.'
# Each row, column and 3x3 box has digits 1-9 without repetition
def isValidBoard(board):
    seen = set()
    for r in range(9):
        for c in range(9):
            v = board[r][c]
            if v != '.':
                for key in (("row", r, v), ("column", c, v), ("box", r // 3, c // 3, v)):
                    if key in seen:
                        return False, key
                    seen.add(key)
    return True, None
def isSafe(board, r, c, d):
    for i in range(9):
        if board[r][i] == d or board[i][c] == d:
            return False
        if board[3 * (r // 3) + i // 3][3 * (c // 3) + i % 3] == d:
            return False
    return True
def solve(board):
    for r in range(9):
        for c in range(9):
            if board[r][c] == '.':
                for d in "123456789":
                    if isSafe(board, r, c, d):
                        board[r][c] = d
                        if solve(board):
                            return True
                        board[r][c] = '.'
                return False
    return True
def show(board):
    for r in range(9):
        if r in (3, 6):
            print("-" * 27)
        row = ""
        for c in range(9):
            if c in (3, 6):
                row += "| "
            row += board[r][c] + " "
        print(row)
board = [["5", "3", ".", ".", "7", ".", ".", ".", "."],
         ["6", ".", ".", "1", "9", "5", ".", ".", "."],
         [".", "9", "8", ".", ".", ".", ".", "6", "."],
         ["8", ".", ".", ".", "6", ".", ".", ".", "3"],
         ["4", ".", ".", "8", ".", "3", ".", ".", "1"],
         ["7", ".", ".", ".", "2", ".", ".", ".", "6"],
         [".", "6", ".", ".", ".", ".", "2", "8", "."],
         [".", ".", ".", "4", "1", "9", ".", ".", "5"],
         [".", ".", ".", ".", "8", ".", ".", "7", "9"]]
valid, key = isValidBoard(board)
print("Valid Sudoku:", str(valid).lower())
if valid:
    solve(board)
    print("Completed Sudoku:")
    show(board)
else:
    print("Reason: Duplicate", key[-1], "found in the", key[0])

# Q41: Find All Words in Grid
# Solves: finds all given words that can be formed in the grid using a Trie + DFS backtracking
# Constraints:
# 1 <= m, n <= 12
# 1 <= words.length <= 3 * 10^4
# 1 <= word.length <= 10
# Move up, down, left, right only
# A cell cannot be reused in a word
def findWords(board, words):
    trie = {}
    for w in words:
        node = trie
        for ch in w:
            node = node.setdefault(ch, {})
        node['#'] = w
    rows, cols = len(board), len(board[0])
    found = []
    def dfs(r, c, node):
        ch = board[r][c]
        if ch not in node:
            return
        nxt = node[ch]
        if '#' in nxt:
            found.append(nxt['#'])
            del nxt['#']
        board[r][c] = '*'
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] != '*':
                dfs(nr, nc, nxt)
        board[r][c] = ch
    for r in range(rows):
        for c in range(cols):
            dfs(r, c, trie)
    return sorted(found)
grid = [["o", "a", "a", "n"], ["e", "t", "a", "e"], ["i", "h", "k", "r"], ["i", "f", "l", "v"]]
print(findWords(grid, ["oath", "pea", "eat", "rain"]))

# Q42: House Robber
# Solves: finds the maximum money that can be robbed without robbing two adjacent houses
# Constraints:
# 1 <= nums.length <= 100
# 0 <= nums[i] <= 400
def rob(nums):
    prev, curr = 0, 0
    for n in nums:
        prev, curr = curr, max(curr, prev + n)
    return curr
print(rob([2, 7, 9, 3, 1]))

# Q43: Find Euler Path
# Solves: checks if an undirected graph has an Euler path (visits every edge once), prints degrees, odd nodes, start node and the path
# Constraints:
# 1 <= n <= 1000
# Graph must be connected
# Odd degree nodes must be 0 or 2
def eulerPath(n, edges):
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    degree = [len(a) for a in adj]
    odd = [i for i in range(n) if degree[i] % 2 == 1]
    start = odd[0] if odd else next((i for i in range(n) if degree[i] > 0), 0)
    seen = {start}
    stack = [start]
    while stack:
        u = stack.pop()
        for v in adj[u]:
            if v not in seen:
                seen.add(v)
                stack.append(v)
    connected = all(degree[i] == 0 or i in seen for i in range(n))
    exists = connected and len(odd) in (0, 2)
    print("Euler Path Exists:", str(exists).lower())
    print("Node Degrees:")
    for i in range(n):
        print(i, "→", degree[i])
    print("Odd Degree Nodes:", odd)
    if not exists:
        reasons = []
        if len(odd) not in (0, 2):
            reasons.append("More than 2 nodes have odd degree")
        if not connected:
            reasons.append("graph is disconnected")
        print("Reason:", " and ".join(reasons))
        return
    print("Start Node:", start)
    stack = [start]
    path = []
    while stack:
        u = stack[-1]
        if adj[u]:
            v = adj[u].pop(0)
            adj[v].remove(u)
            stack.append(v)
        else:
            path.append(stack.pop())
    path.reverse()
    print("Euler Path:", " → ".join(map(str, path)))
eulerPath(4, [[0, 1], [1, 2], [2, 0], [1, 3]])

# Q44: Rotate Image
# Solves: rotates an n x n matrix 90 degrees clockwise in place (transpose, then reverse each row)
# Constraints:
# n == matrix.length == matrix[i].length
# 1 <= n <= 20
# -1000 <= matrix[i][j] <= 1000
# Rotate in place, no extra 2D matrix
def rotate(matrix):
    n = len(matrix)
    for i in range(n):
        for j in range(i + 1, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
    for row in matrix:
        row.reverse()
matrix = [[5, 1, 9, 11], [2, 4, 8, 10], [13, 3, 6, 7], [15, 14, 12, 16]]
rotate(matrix)
print(matrix)

# Q45: Climbing Stairs with Patterns
# Solves: counts the ways to climb n steps (1 or 2 at a time) and prints every pattern
# Constraints:
# 1 <= n <= 45
def climb(n):
    patterns = []
    def build(remaining, path):
        if remaining == 0:
            patterns.append(" + ".join(map(str, path)))
            return
        for step in (1, 2):
            if step <= remaining:
                build(remaining - step, path + [step])
    build(n, [])
    return patterns
patterns = climb(4)
print("Total Ways:", len(patterns))
print("Patterns:")
for p in patterns:
    print(p)

# Q46: Filter Characters from a String
# Solves: removes from target every character that appears in the reference string
# Constraints:
# 1 <= target.length <= 10^5
# 1 <= reference.length <= 10^5
# Strings contain only lowercase English letters
def filterChars(target, reference):
    remove = set(reference)
    return ''.join(c for c in target if c not in remove)
print(filterChars("programming", "grm"))

# Q47: Sum of Odd Numbers in a List
# Solves: finds the sum of all odd numbers using three approaches (regular function, list comprehension, user-defined function)
# Constraints:
# 1 <= nums.length <= 100
# -1000 <= nums[i] <= 1000
def sumOddRegular(nums):
    total = 0
    for n in nums:
        if n % 2 != 0:
            total += n
    return total
def sumOddComprehension(nums):
    return sum([n for n in nums if n % 2 != 0])
def isOdd(n):
    return n % 2 != 0
def sumOddUserDefined(nums):
    return sum(n for n in nums if isOdd(n))
nums = [10, 15, 20, 25, 30, 35]
print(sumOddRegular(nums))
print(sumOddComprehension(nums))
print(sumOddUserDefined(nums))

# Q48: Palindrome Number Using a Decorator Function
# Solves: checks if a number is a palindrome and prints the result using a decorator
# Constraints:
# 0 <= num <= 10^9
# The input must be a non-negative integer
def showResult(func):
    def wrapper(num):
        if func(num):
            print(f"{num} is a Palindrome")
        else:
            print(f"{num} is Not a Palindrome")
    return wrapper
@showResult
def isPalindrome(num):
    return str(num) == str(num)[::-1]
isPalindrome(121)
isPalindrome(1234)

# Q49: Cumulative Average Using a Closure Function
# Solves: prints the running average after each number is entered, using a closure that remembers a list
# Constraints:
# 1 <= n <= 100
# -1000 <= num <= 1000
def average():
    numbers = []
    def add(num):
        numbers.append(num)
        return sum(numbers) / len(numbers)
    return add
n = int(input("Input n: "))
getAverage = average()
for _ in range(n):
    num = int(input("Enter number: "))
    print("Cumulative Average:", getAverage(num))

# Q50: Remove Elements Greater Than 20 Using Decorator and Filter
# Solves: removes all values greater than 20 from a list using filter(), wrapped by a decorator
# Constraints:
# 1 <= nums.length <= 100
# 0 <= nums[i] <= 1000
# Must use both a decorator function and filter()
def showResult(func):
    def wrapper(nums):
        result = func(nums)
        print(result)
        return result
    return wrapper
@showResult
def removeGreater(nums):
    return list(filter(lambda x: x <= 20, nums))
removeGreater([5, 10, 23, 40, 8])

# Q51: File and Directory Management Using os and time Modules
# Solves: creates folders and a file, then shows directory info, total file size, timestamps and directory contents
# Constraints:
# Use os, os.path and time modules
# Create the directory and file before retrieving their information
# makedirs must not give an error if the directories already exist
import os
import time
folder = "My_Project/assignments/task1"
os.makedirs(folder, exist_ok=True)
print("Current Working Directory:", os.getcwd())
print("Byte String Format:", os.getcwdb())
file_path = os.path.join(folder, "sample.py")
with open(file_path, "w") as f:
    f.write("print('Python Assignment')")
print(os.path.isdir(folder))
total_size = 0
for root, dirs, files in os.walk("My_Project"):
    for name in files:
        total_size += os.path.getsize(os.path.join(root, name))
print("total_size:", total_size, "bytes")
print("access time:", time.ctime(os.path.getatime(file_path)))
print("Last modified time:", time.ctime(os.path.getmtime(file_path)))
print("list of files in the directory:", os.listdir(folder))

# Q52: CSV Data Cleaning and JSON File Conversion
# Solves: cleans employee CSV data (strip spaces, skip missing/invalid age or salary) and saves valid records as JSON
# Constraints:
# The input must be in CSV format
# Age must be a valid integer
# Salary must be a valid numeric value
# Records with missing or invalid age/salary are skipped
# Cleaned output is stored in JSON format
import csv
import json
raw_data = """Name,Age,Salary,Join Date
Alice, 30, 95000, 2015-03-01
Bob, , 60000, 2018-07-15
Charlie, 35, Unknown, 2024-02-01
Diana, 40, 110000, 2021-11-03"""
lines = raw_data.split("\n")
cleaned_records = []
for row in csv.DictReader(lines):
    row = {key.strip(): value.strip() for key, value in row.items()}
    if row["Age"] == "" or row["Salary"] == "" or row["Salary"] == "Unknown":
        continue
    try:
        age = int(row["Age"])
        salary = float(row["Salary"])
    except ValueError:
        continue
    cleaned_records.append({"name": row["Name"], "age": age, "salary": salary, "join_date": row["Join Date"]})
with open("cleaned_data.json", "w") as f:
    json.dump(cleaned_records, f, indent=2)
print(open("cleaned_data.json").read())

# Q53: Longest Substring Without Repeating Characters (Sliding Window)
# Solves: finds the length of the longest substring with no repeated characters using a window and a Boolean visited array
# Constraints:
# 0 <= s.length <= 10^5
# The string contains only lowercase English letters (a-z)
# Must use the sliding window technique
s = input("Enter a string: ")
visited = [False] * 26
left = 0
best = 0
for right in range(len(s)):
    idx = ord(s[right]) - ord('a')
    while visited[idx]:
        visited[ord(s[left]) - ord('a')] = False
        left += 1
    visited[idx] = True
    best = max(best, right - left + 1)
print("Length of the longest unique substring:", best)

# Q54: Generator Function to Extract Vowels from a Name
# Solves: yields only the vowels of a name one at a time using a generator
# Constraints:
# Not given in the question (vowels are aeiouAEIOU)
# Must use a generator function getvowels() with yield
def getvowels(name):
    vowels = "aeiouAEIOU"
    for ch in name:
        if ch in vowels:
            yield ch
name = input("Enter name: ")
for v in getvowels(name):
    print(v)

# Q55: User-Defined Iterator for Decimal Values
# Solves: creates an iterator class that gives values from start to stop (inclusive) with a given step
# Constraints:
# start = 0.0, stop = 1.0, step = 0.25
# Must use __iter__() and __next__() and raise StopIteration
class NumberIterator:
    def __init__(self, start, stop, step):
        self.current = start
        self.stop = stop
        self.step = step
    def __iter__(self):
        return self
    def __next__(self):
        if self.current > self.stop:
            raise StopIteration
        value = self.current
        self.current += self.step
        return value
for value in NumberIterator(0.0, 1.0, 0.25):
    print(value)

# Q56: Move All Zeros to the End of a List
# Solves: moves all zeros to the end while keeping the order of non-zero elements, using list comprehension
# Constraints:
# 1 <= len(l) <= 100
# List elements are integers
# Original relative order of non-zero elements is maintained
# Must use list comprehension
l = [4, 0, 5, 0, 2, 0, 8]
non_zero = [x for x in l if x != 0]
zeros = [x for x in l if x == 0]
print(non_zero + zeros)

# Q57: Student Performance Analyzer
# Solves: finds each student's average, the highest average, a random student, today's date, a grade count and the total marks
# Constraints:
# Not given in the question
# Use random, datetime, collections.Counter and functools.reduce
import random
from datetime import date
from collections import Counter
from functools import reduce
students = {"Tarun": [82, 91, 78], "Karthik": [65, 72, 68], "Chadrika": [91, 95, 89], "Trisha": [76, 81, 79], "Atul": [88, 84, 92]}
averages = {name: sum(marks) / len(marks) for name, marks in students.items()}
for name, avg in averages.items():
    print(name, "average:", round(avg, 2))
top = max(averages, key=averages.get)
print("Highest average:", top, round(averages[top], 2))
print("Randomly selected student:", random.choice(list(students)))
print("Current date:", date.today())
def grade(avg):
    if avg >= 90:
        return "A"
    if avg >= 80:
        return "B"
    if avg >= 70:
        return "C"
    return "D"
print("Grade count:", dict(Counter(grade(avg) for avg in averages.values())))
all_marks = [m for marks in students.values() for m in marks]
print("Total marks:", reduce(lambda a, b: a + b, all_marks))

# Q58: Automated Course Project Team Allocation
# Solves: groups students by department, randomly picks a team of the given size, and prints its total and average marks
# Constraints:
# 12 students from CSE, Data Science, AI and Cyber Security
# Team size is given on the command line: python allocation.py 3
# Use defaultdict, itertools.combinations, random.sample, functools.reduce, math, datetime and sys.argv
import sys
import math
import random
from itertools import combinations
from functools import reduce
from collections import defaultdict
from datetime import datetime
team_size = int(sys.argv[1])
students = [("Anita", "CSE", 85), ("Rahul", "CSE", 78), ("Priya", "CSE", 92),
            ("Arjun", "Data Science", 88), ("Meera", "Data Science", 76), ("Sneha", "Data Science", 81),
            ("Vikram", "AI", 69), ("Divya", "AI", 90), ("Rohan", "AI", 74),
            ("Neha", "Cyber Security", 83), ("Aman", "Cyber Security", 79), ("Isha", "Cyber Security", 87)]
groups = defaultdict(list)
for name, dept, marks in students:
    groups[dept].append((name, marks))
eligible = [d for d in groups if len(groups[d]) >= team_size]
if not eligible:
    sys.exit("No department has enough students")
dept = random.choice(eligible)
team = random.sample(list(combinations(groups[dept], team_size)), 1)[0]
total = reduce(lambda a, b: a + b, [marks for name, marks in team])
average = math.fsum(marks for name, marks in team) / team_size
print("===== PROJECT TEAM ALLOCATION =====")
print("Team Size:", team_size)
print("Allocation Date:", datetime.now().strftime("%d-%m-%Y"))
print("Department:", dept)
print("Selected Team:")
for i, (name, marks) in enumerate(team, 1):
    print(f"{i}. {name} - {marks}")
print("Total Marks:", total)
print(f"Average Marks: {average:.2f}")

# Q59: Student Marks Management System
# Solves: reads student name and marks with validation, stores valid records in a file, and repeats until the user stops
# Constraints:
# Name cannot be empty (use assert)
# Marks must be numeric (handle ValueError)
# Marks must be between 0 and 100 (raise InvalidMarksError)
# Valid records are stored in student_records.txt
# Use try, except and finally, and a loop for multiple students
class InvalidMarksError(Exception):
    pass
while True:
    try:
        name = input("Enter student name: ").strip()
        assert name != "", "Name cannot be empty"
        marks = float(input("Enter marks: "))
        if marks < 0 or marks > 100:
            raise InvalidMarksError("Marks must be between 0 and 100")
        with open("student_records.txt", "a") as f:
            f.write(f"{name},{marks}\n")
        print("Record saved")
    except AssertionError as e:
        print("Error:", e)
    except ValueError:
        print("Error: Marks must be numeric")
    except InvalidMarksError as e:
        print("Error:", e)
    finally:
        print("Record processing completed")
    if input("Enter another record? (yes/no): ").lower() != "yes":
        break

# Q60: Insert a Sensor Reading into a NumPy Array
# Solves: inserts a validated integer into a NumPy array at a chosen position
# Constraints:
# The element must contain only digits (check with isdigit())
# Non-digit input raises ValueError
# Invalid position raises IndexError
# Use try, except and finally
import numpy as np
readings = np.array([10, 20, 30, 40, 50])
print("Original array:", readings)
try:
    position = int(input("Enter position: "))
    element = input("Enter element: ")
    if not element.isdigit():
        raise ValueError("Only integer digits are allowed")
    if position < 0 or position > len(readings):
        raise IndexError("Invalid position")
    readings = np.insert(readings, position, int(element))
    print("Updated array:", readings)
except ValueError as e:
    print("ValueError:", e)
except IndexError as e:
    print("IndexError:", e)
finally:
    print("Operation completed")

# Q61: Precious Metal Loan Management
# Solves: calculates loan interest from metal type, purity, amount and tenure, handling missing or invalid inputs with exceptions
# Constraints:
# Metal: Gold, Silver or Platinum
# Gold purity: 18, 22 or 24
# Silver purity: 925, 950 or 999
# Platinum purity: 900, 950 or 999
# Missing arguments raise TypeError
# Invalid metal or purity raises ValueError
# Use try, except, else and finally
rates = {"gold": {18: 12, 22: 10, 24: 8}, "silver": {925: 14, 950: 13, 999: 12}, "platinum": {900: 11, 950: 10, 999: 9}}
def calculate_interest(metal, purity, amount, tenure):
    metal = metal.lower()
    if metal not in rates:
        raise ValueError("Invalid metal type")
    if purity not in rates[metal]:
        raise ValueError("Unsupported purity")
    return amount * rates[metal][purity] * tenure / 100
def process(*args):
    try:
        interest = calculate_interest(*args)
    except TypeError as e:
        print("TypeError:", e)
    except ValueError as e:
        print("ValueError:", e)
    else:
        print("Interest:", interest)
    finally:
        print("Processing completed")
process("gold", 22, 500000, 2)
process()
process("gold")
process("gold", 22)
process("gold", 22, 500000)
process("silver")
process("diamond", 999, 100000, 2)
process("gold", 15, 100000, 2)

# Q62: Rat in a Maze Using Backtracking
# Solves: finds a path for the rat from (0,0) to (N-1,N-1) through open cells (1) using backtracking
# Constraints:
# 2 <= N <= 10
# maze[i][j] is 0 or 1
# Start and destination cells must be open
# A cell cannot be visited more than once in a path
# Moves: Up, Down, Left, Right
def solveMaze(maze):
    n = len(maze)
    path = [[0] * n for _ in range(n)]
    def move(r, c):
        if r < 0 or c < 0 or r >= n or c >= n or maze[r][c] == 0 or path[r][c] == 1:
            return False
        path[r][c] = 1
        if r == n - 1 and c == n - 1:
            return True
        for dr, dc in ((1, 0), (0, 1), (-1, 0), (0, -1)):
            if move(r + dr, c + dc):
                return True
        path[r][c] = 0
        return False
    if move(0, 0):
        print("Solution Path:")
        for row in path:
            print(*row)
    else:
        print("No solution exists")
solveMaze([[1, 0, 0, 0], [1, 1, 0, 1], [0, 1, 0, 0], [1, 1, 1, 1]])

# Q63: Debugging a Coin-Toss Game
# Solves: coin toss prediction game debugged with breakpoint() and pdb commands
# Constraints:
# Not given in the question
# At the (Pdb) prompt type: p guess, p toss, p type(guess), n, c
import random
guess = input("Guess heads or tails: ").strip().lower()
toss = random.choice(["heads", "tails"])
breakpoint()
result = toss == guess
print("Toss:", toss)
print("You win!" if result else "You lose!")

# Q64: Printer Class with Three Objects
# Solves: creates a Printer class (capacity, colour/mono, type), makes three printers and shows their object ids
# Constraints:
# Not given in the question
class Printer:
    def __init__(self, capacity, tone, printer_type):
        self.capacity = capacity
        self.tone = tone
        self.printer_type = printer_type
printer1 = Printer(500, "Color", "Laser")
printer2 = Printer(300, "Mono", "Inkjet")
printer3 = Printer(1000, "Mono", "Dot Matrix")
for p in (printer1, printer2, printer3):
    print(p.capacity, p.tone, p.printer_type, "-> id:", id(p))

# Q65: MovieTicket Class with Three Objects
# Solves: creates a MovieTicket class with a constructor (movie_name, theatre, seat_number) and makes three tickets
# Constraints:
# Not given in the question
class MovieTicket:
    def __init__(self, movie_name, theatre, seat_number):
        self.movie_name = movie_name
        self.theatre = theatre
        self.seat_number = seat_number
ticket1 = MovieTicket("Interstellar", "PVR Mysuru", "A1")
ticket2 = MovieTicket("Inception", "INOX Mysuru", "B5")
ticket3 = MovieTicket("Dangal", "Cinepolis Mysuru", "C10")
for t in (ticket1, ticket2, ticket3):
    print(t.movie_name, "|", t.theatre, "|", t.seat_number)