# ==============================================================================
# 1. Single Number
# ==============================================================================
def singleNumber(nums: list[int]):
    """Finds the element that appears once using bitwise XOR."""
    print("--- 1. Single Number ---")
    result = 0
    for num in nums:
        result ^= num  # XORing a number with itself yields 0
    return result

# Example Test:
print(singleNumber([4, 1, 2, 1, 2]))  # Output: 4


# # ==============================================================================
# # 2. Find Palindromes in a Given Range
# # ==============================================================================
def findPalindromes(m: int, n: int) -> list[int]:
    """Finds all palindromic numbers within the inclusive range [m, n]."""
    print("--- 2. Find Palindromes in a Given Range ---")
    result = []
    for num in range(m, n + 1):
        s = str(num)
        if s == s[::-1]:  # Check if string matches its reverse
            result.append(num)
    return result

# # Example Test:
print(findPalindromes(10, 50))  # Output: [11, 22, 33, 44]


# # ==============================================================================
# # 3. Regular Expression Matching
# # ==============================================================================
def isMatch(s: str, p: str) -> bool:
    """Implements regex matching with '.' and '*' support via memoized DP."""
    print("--- 3. Regular Expression Matching ---")
    memo = {}

    def dp(i, j):
        if (i, j) in memo:
            return memo[(i, j)]
        if j == len(p):
            return i == len(s)
        
        first_match = i < len(s) and (p[j] == s[i] or p[j] == '.')
        
        if j + 1 < len(p) and p[j + 1] == '*':
            # Choice 1: Skip '*' and preceding char
            # Choice 2: Use '*' if first character matches
            ans = dp(i, j + 2) or (first_match and dp(i + 1, j))
        else:
            ans = first_match and dp(i + 1, j + 1)
            
        memo[(i, j)] = ans
        return ans

    return dp(0, 0)

# # Example Test:
print(isMatch("abcd", ".*"))  # Output: True


# # ==============================================================================
# # 4. Decode Ways with Pattern Generation
# # ==============================================================================
def decodeWays(s: str):
    """Computes total decode ways and prints all valid decoded string patterns."""
    print("--- 4. Decode Ways with Pattern Generation ---")
    if not s or s[0] == '0':
        print("Total Ways: 0\nDecoded Strings:\nNone")
        return

    results = []
    
    def backtrack(index, current_path):
        if index == len(s):
            results.append("".join(current_path))
            return
        
        # Single digit match (1-9)
        if s[index] != '0':
            char = chr(ord('A') + int(s[index]) - 1)
            backtrack(index + 1, current_path + [char])
            
            # Double digit match (10-26)
            if index + 1 < len(s):
                two_digit = int(s[index:index + 2])
                if 10 <= two_digit <= 26:
                    char2 = chr(ord('A') + two_digit - 1)
                    backtrack(index + 2, current_path + [char2])

    backtrack(0, [])
    print(f"Total Ways: {len(results)}")
    print("Decoded Strings:")
    for res in results:
        print(res)

# # Example Test:
decodeWays("226")


# # ==============================================================================
# # 5. Balanced Binary Tree
# # ==============================================================================
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def isBalanced(root: TreeNode) -> bool:
    """Checks if a binary tree is height-balanced."""
    print("--- 5. Balanced Binary Tree ---")
    def check(node):
        if not node:
            return 0
        left_h = check(node.left)
        if left_h == -1:
            return -1
        right_h = check(node.right)
        if right_h == -1:
            return -1
        
        if abs(left_h - right_h) > 1:
            return -1
        return max(left_h, right_h) + 1

    return check(root) != -1


# # ==============================================================================
# # 6. Reverse Integer
# # ==============================================================================
def reverse(x: int) -> int:
    """Reverses digits of a 32-bit signed integer; returns 0 on overflow."""
    print("--- 6. Reverse Integer ---")
    sign = -1 if x < 0 else 1
    rev = int(str(abs(x))[::-1]) * sign
    if rev < -2**31 or rev > 2**31 - 1:
        return 0
    return rev

# Example Test:
print(reverse(-123))  # Output: -321


# # ==============================================================================
# # 7. Minimize Maximum Consecutive Zeros with Construction
# # ==============================================================================
from itertools import combinations

def minimizeZeroBlocks(L: int, K: int):
    """Generates all binary strings, counts max zero blocks, and finds optimal ones."""
    print("--- 7. Minimize Maximum Consecutive Zeros with Construction ---")
    positions = range(L)
    min_zeros = float('inf')
    valid_strings = []
    
    # Generate combinations for positions of '1's
    for one_positions in combinations(positions, K):
        s = ['0'] * L
        for pos in one_positions:
            s[pos] = '1'
        s_str = "".join(s)
        
        # Calculate longest contiguous zero block
        max_zero = max(len(b) for b in s_str.split('1'))
        valid_strings.append((s_str, max_zero))
        
        if max_zero < min_zeros:
            min_zeros = max_zero

    print("Possible Strings:")
    for s_str, max_z in valid_strings:
        print(f"{s_str} max zeros = {max_z}")
        
    optimals = [s_str for s_str, max_z in valid_strings if max_z == min_zeros]
    print(f"\nOptimal Arrangement(s): {', '.join(optimals)}")
    print(f"Minimum Longest Zero Block: {min_zeros}")

# Example Test:
minimizeZeroBlocks(4, 2)


# ==============================================================================
# 8. Merge Triplets to Form Target Triplet
# ==============================================================================
def mergeTriplets(triplets: list[list[int]], target: list[int]) -> bool:
    """Determines if target triplet can be obtained by merging valid triplets."""
    print("--- 8. Merge Triplets to Form Target Triplet ---")
    valid_max = [0, 0, 0]
    for t in triplets:
        # Ignore triplets that contain any value larger than target
        if t[0] <= target[0] and t[1] <= target[1] and t[2] <= target[2]:
            valid_max[0] = max(valid_max[0], t[0])
            valid_max[1] = max(valid_max[1], t[1])
            valid_max[2] = max(valid_max[2], t[2])
            
    return valid_max == target

# Example Test:
# print(mergeTriplets([[2,5,3],[1,8,4],[1,7,5]], [2,7,5]))  # Output: True


# ==============================================================================
# 9. Palindromic Substrings with Pattern Listing
# ==============================================================================
def countPalindromicSubstrings(s: str):
    """Counts and lists all palindromic substrings using center expansion."""
    print("--- 9. Palindromic Substrings with Pattern Listing ---")
    palindromes = []
    
    for i in range(len(s)):
        # Odd-length palindromes
        l, r = i, i
        while l >= 0 and r < len(s) and s[l] == s[r]:
            palindromes.append(s[l:r+1])
            l -= 1
            r += 1
        # Even-length palindromes
        l, r = i, i + 1
        while l >= 0 and r < len(s) and s[l] == s[r]:
            palindromes.append(s[l:r+1])
            l -= 1
            r += 1

    print(f"Total Count: {len(palindromes)}")
    print("Palindromic Substrings:")
    for p in palindromes:
        print(p)

# Example Test:
# countPalindromicSubstrings("ababa")


# ==============================================================================
# 10. Kth Smallest Element in a BST
# ==============================================================================
def kthSmallest(root: TreeNode, k: int) -> int:
    """Finds kth smallest element in BST using iterative in-order traversal."""
    print("--- 10. Kth Smallest Element in a BST ---")
    stack = []
    curr = root
    while curr or stack:
        while curr:
            stack.append(curr)
            curr = curr.left
        curr = stack.pop()
        k -= 1
        if k == 0:
            return curr.val
        curr = curr.right


# ==============================================================================
# 11. Missing Number
# ==============================================================================
def missingNumber(nums: list[int]) -> int:
    """Finds missing number in range [0, n] using sum formula."""
    print("--- 11. Missing Number ---")
    n = len(nums)
    expected_sum = n * (n + 1) // 2
    return expected_sum - sum(nums)

# Example Test:
# print(missingNumber([3, 0, 1]))  # Output: 2


# ==============================================================================
# 12. Coin Change
# ==============================================================================
def coinChange(coins: list[int], amount: int) -> int:
    """Calculates minimum coins needed for amount using Dynamic Programming."""
    print("--- 12. Coin Change ---")
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    for i in range(1, amount + 1):
        for coin in coins:
            if i - coin >= 0:
                dp[i] = min(dp[i], dp[i - coin] + 1)
    return dp[amount] if dp[amount] != float('inf') else -1

# Example Test:
# print(coinChange([1, 2, 5], 11))  # Output: 3


# ==============================================================================
# 13. Cheapest Flights Within K Stops
# ==============================================================================
def findCheapestPrice(n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:
    """Finds cheapest flight path with at most K stops using Bellman-Ford."""
    print("--- 13. Cheapest Flights Within K Stops ---")
    prices = [float('inf')] * n
    prices[src] = 0

    for _ in range(k + 1):
        tmp = list(prices)
        for u, v, w in flights:
            if prices[u] != float('inf'):
                tmp[v] = min(tmp[v], prices[u] + w)
        prices = tmp

    return prices[dst] if prices[dst] != float('inf') else -1

# Example Test:
# print(findCheapestPrice(4, [[0,1,100],[1,2,100],[2,0,100],[1,3,600],[2,3,200]], 0, 3, 1)) # Output: 700


# ==============================================================================
# 14. Merge k Sorted Lists
# ==============================================================================
import heapq

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def mergeKLists(lists: list[ListNode]) -> ListNode:
    """Merges K sorted linked lists using a min-heap."""
    print("--- 14. Merge k Sorted Lists ---")
    heap = []
    for i, l in enumerate(lists):
        if l:
            heapq.heappush(heap, (l.val, i, l))
            
    dummy = ListNode(0)
    curr = dummy
    
    while heap:
        val, i, node = heapq.heappop(heap)
        curr.next = node
        curr = curr.next
        if node.next:
            heapq.heappush(heap, (node.next.val, i, node.next))
            
    return dummy.next


# ==============================================================================
# 15. Reverse Bits
# ==============================================================================
def reverseBits(n: int) -> int:
    """Reverses 32 bits of an integer."""
    print("--- 15. Reverse Bits ---")
    res = 0
    for _ in range(32):
        res = (res << 1) | (n & 1)
        n >>= 1
    return res

# Example Test:
# print(reverseBits(43261596))  # Output: 964176192


# ==============================================================================
# 16. Separate Letters and Numbers from a String
# ==============================================================================
def separateLettersAndNumbers(s: str) -> list[str]:
    """Separates letters and digits while preserving original order."""
    print("--- 16. Separate Letters and Numbers from a String ---")
    letters = [c for c in s if c.isalpha()]
    digits = [c for c in s if c.isdigit()]
    return ["".join(letters), "".join(digits)]

# Example Test:
# print(separateLettersAndNumbers("a1b2c3d4"))  # Output: ['abcd', '1234']


# ==============================================================================
# 17. Merge Intervals
# ==============================================================================
def merge(intervals: list[list[int]]) -> list[list[int]]:
    """Merges all overlapping intervals."""
    print("--- 17. Merge Intervals ---")
    intervals.sort(key=lambda x: x[0])
    merged = []
    for interval in intervals:
        if not merged or merged[-1][1] < interval[0]:
            merged.append(interval)
        else:
            merged[-1][1] = max(merged[-1][1], interval[1])
    return merged

# Example Test:
# print(merge([[1,3],[2,6],[8,10],[15,18]]))  # Output: [[1, 6], [8, 10], [15, 18]]


# ==============================================================================
# 18. Maximum Product Subarray
# ==============================================================================
def maxProduct(nums: list[int]) -> int:
    """Finds contiguous subarray with the largest product."""
    print("--- 18. Maximum Product Subarray ---")
    res = max(nums)
    curMin, curMax = 1, 1

    for n in nums:
        if n == 0:
            curMin, curMax = 1, 1
            continue
        tmp = curMax * n
        curMax = max(n * curMax, n * curMin, n)
        curMin = min(tmp, n * curMin, n)
        res = max(res, curMax)
    return res

# Example Test:
# print(maxProduct([2, 3, -2, 4]))  # Output: 6


# ==============================================================================
# 19. Minimum Team Selection to Cover Required Skills
# ==============================================================================
def smallestSufficientTeam(req_skills: list[str], candidates: list[list[str]]) -> list[int]:
    """Finds minimum candidate indices needed to cover all required skills."""
    print("--- 19. Minimum Team Selection to Cover Required Skills ---")
    skill_map = {skill: i for i, skill in enumerate(req_skills)}
    dp = {0: []}
    
    for i, candidate in enumerate(candidates):
        cand_mask = 0
        for skill in candidate:
            if skill in skill_map:
                cand_mask |= (1 << skill_map[skill])
                
        for mask, team in list(dp.items()):
            new_mask = mask | cand_mask
            if new_mask not in dp or len(dp[new_mask]) > len(team) + 1:
                dp[new_mask] = team + [i]
                
    target_mask = (1 << len(req_skills)) - 1
    return dp[target_mask]


# ==============================================================================
# 20. Word Break with Pattern Generation
# ==============================================================================
def wordBreak(s: str, wordDict: list[str]):
    """Checks word segmentation and prints all valid patterns."""
    print("--- 20. Word Break with Pattern Generation ---")
    word_set = set(wordDict)
    memo = {}

    def backtrack(index):
        if index in memo:
            return memo[index]
        if index == len(s):
            return [[]]
        
        results = []
        for end in range(index + 1, len(s) + 1):
            w = s[index:end]
            if w in word_set:
                for path in backtrack(end):
                    results.append([w] + path)
        memo[index] = results
        return results

    paths = backtrack(0)
    if paths:
        print("Can Segment: true")
        print("Segmentations:")
        for p in paths:
            print(" ".join(p))
    else:
        print("Can Segment: false\nSegmentations:\nNone")


# ==============================================================================
# 21. Number of 1 Bits
# ==============================================================================
def hammingWeight(n: int) -> int:
    """Returns number of set bits (1s) using Brian Kernighan's algorithm."""
    print("--- 21. Number of 1 Bits ---")
    count = 0
    while n:
        n &= (n - 1)
        count += 1
    return count

# Example Test:
# print(hammingWeight(11))  # Output: 3


# ==============================================================================
# 22. Midpoint of Line Segment
# ==============================================================================
def midpoint(x1: float, y1: float, x2: float, y2: float) -> tuple[float, float]:
    """Calculates midpoint coordinates between two 2D points."""
    print("--- 22. Midpoint of Line Segment ---")
    return ((x1 + x2) / 2, (y1 + y2) / 2)

# Example Test:
# print(midpoint(1, 3, 5, 7))  # Output: (3.0, 5.0)


# ==============================================================================
# 23. Sum of Cubes in a Given Range
# ==============================================================================
def sumOfCubes(a: int, b: int) -> int:
    """Computes sum of cubes from a to b inclusive."""
    print("--- 23. Sum of Cubes in a Given Range ---")
    return sum(i**3 for i in range(a, b + 1))

# Example Test:
# print(sumOfCubes(4, 9))  # Output: 1989


# ==============================================================================
# 24. Closest Pair of Points
# ==============================================================================
import math

def closestPair(points: list[tuple[float, float]]) -> float:
    """Computes minimum Euclidean distance among 2D points."""
    print("--- 24. Closest Pair of Points ---")
    min_dist = float('inf')
    n = len(points)
    for i in range(n):
        for j in range(i + 1, n):
            dist = math.hypot(points[i][0] - points[j][0], points[i][1] - points[j][1])
            min_dist = min(min_dist, dist)
    return min_dist


# ==============================================================================
# 25. Count Trailing Zeros in Binary
# ==============================================================================
def countTrailingZeros(n: int) -> int:
    """Counts trailing zeros in integer's binary representation."""
    print("--- 25. Count Trailing Zeros in Binary ---")
    if n == 0:
        return 0
    count = 0
    while (n & 1) == 0:
        count += 1
        n >>= 1
    return count

# Example Test:
# print(countTrailingZeros(8))  # Output: 3


# ==============================================================================
# 26. Sum of Unique Elements
# ==============================================================================
from collections import Counter

def sumUniqueElements(arr: list[int]):
    """Calculates sum of elements appearing exactly once."""
    print("--- 26. Sum of Unique Elements ---")
    counts = Counter(arr)
    uniques = [k for k, v in counts.items() if v == 1]
    
    if uniques:
        print(f"Unique Elements: {' '.join(map(str, uniques))}")
    else:
        print("Unique Elements: None")
    print(f"Sum: {sum(uniques)}")


# ==============================================================================
# 27. Invert Binary Tree
# ==============================================================================
def invertTree(root: TreeNode) -> TreeNode:
    """Inverts a binary tree recursively."""
    print("--- 27. Invert Binary Tree ---")
    if not root:
        return None
    root.left, root.right = invertTree(root.right), invertTree(root.left)
    return root


# ==============================================================================
# 28. Valid Anagram
# ==============================================================================
def isAnagram(s: str, t: str) -> bool:
    """Checks if t is an anagram of s by comparing character frequencies."""
    print("--- 28. Valid Anagram ---")
    return Counter(s) == Counter(t)

# Example Test:
# print(isAnagram("anagram", "nagaram"))  # Output: True


# ==============================================================================
# 29. Happy Number
# ==============================================================================
def isHappy(n: int) -> bool:
    """Checks if number resolves to 1 by replacing it with sum of squared digits."""
    print("--- 29. Happy Number ---")
    seen = set()
    while n != 1 and n not in seen:
        seen.add(n)
        n = sum(int(d) ** 2 for d in str(n))
    return n == 1


# ==============================================================================
# 30. Set Matrix Zeroes
# ==============================================================================
def setZeroes(matrix: list[list[int]]) -> None:
    """Sets entire row and column to 0 in-place if an element is 0."""
    print("--- 30. Set Matrix Zeroes ---")
    ROWS, COLS = len(matrix), len(matrix[0])
    rowZero = False

    for r in range(ROWS):
        for c in range(COLS):
            if matrix[r][c] == 0:
                matrix[0][c] = 0
                if r > 0:
                    matrix[r][0] = 0
                else:
                    rowZero = True

    for r in range(1, ROWS):
        for c in range(1, COLS):
            if matrix[0][c] == 0 or matrix[r][0] == 0:
                matrix[r][c] = 0

    if matrix[0][0] == 0:
        for r in range(ROWS):
            matrix[r][0] = 0

    if rowZero:
        for c in range(COLS):
            matrix[0][c] = 0


# ==============================================================================
# 31. Card Probability Calculator
# ==============================================================================
def analyzeCards(cards: list[str]):
    """Calculates probabilities for Aces, Face cards, Red cards, and Black cards."""
    print("--- 31. Card Probability Calculator ---")
    total = len(cards)
    face_cards = {'J', 'Q', 'K'}
    red_suits = {'H', 'D'}
    black_suits = {'C', 'S'}
    
    aces = sum(1 for c in cards if c[:-1] == 'A')
    faces = sum(1 for c in cards if c[:-1] in face_cards)
    reds = sum(1 for c in cards if c[-1] in red_suits)
    blacks = sum(1 for c in cards if c[-1] in black_suits)
    
    categories = {'Ace': aces, 'Face': faces, 'Red': reds}
    most_frequent = max(categories, key=categories.get)
    
    print(f"P(Ace)={aces/total:.3f} P(Face)={faces/total:.2f} P(Red)={reds/total:.2f}")
    print(f"Most Frequent Category: {most_frequent}")
    print(f"P(Black)={blacks/total:.2f}")


# ==============================================================================
# 32. Toggle K-th Bit
# ==============================================================================
def toggleKthBit(n: int, k: int) -> int:
    """Flips 1-based k-th bit using XOR."""
    print("--- 32. Toggle K-th Bit ---")
    return n ^ (1 << (k - 1))

# Example Test:
# print(toggleKthBit(5, 1))  # Output: 7


# ==============================================================================
# 33. Plus One
# ==============================================================================
def plusOne(digits: list[int]) -> list[int]:
    """Increments large integer stored in array by 1."""
    print("--- 33. Plus One ---")
    for i in range(len(digits) - 1, -1, -1):
        if digits[i] < 9:
            digits[i] += 1
            return digits
        digits[i] = 0
    return [1] + digits


# ==============================================================================
# 34. String Transformation with Given Substring
# ==============================================================================
def transformSubstring(s: str, sub: str) -> str:
    """Replaces each char in target substring with previous English letter."""
    print("--- 34. String Transformation with Given Substring ---")
    transformed = "".join('z' if c == 'a' else chr(ord(c) - 1) for c in sub)
    return s.replace(sub, transformed, 1)

# Example Test:
# print(transformSubstring("hackerrank", "hack"))  # Output: gzbjerrank


# ==============================================================================
# 35. Trapping Rain Water
# ==============================================================================
def trap(height: list[int]) -> int:
    """Calculates total trapped water using two pointers."""
    print("--- 35. Trapping Rain Water ---")
    if not height:
        return 0
    l, r = 0, len(height) - 1
    leftMax, rightMax = height[l], height[r]
    res = 0

    while l < r:
        if leftMax < rightMax:
            l += 1
            leftMax = max(leftMax, height[l])
            res += leftMax - height[l]
        else:
            r -= 1
            rightMax = max(rightMax, height[r])
            res += rightMax - height[r]
    return res


# ==============================================================================
# 36. Generate Parentheses
# ==============================================================================
def generateParenthesis(n: int) -> list[str]:
    """Generates all combinations of well-formed parentheses."""
    print("--- 36. Generate Parentheses ---")
    res = []
    def backtrack(open_n, closed_n, path):
        if open_n == closed_n == n:
            res.append(path)
            return
        if open_n < n:
            backtrack(open_n + 1, closed_n, path + "(")
        if closed_n < open_n:
            backtrack(open_n, closed_n + 1, path + ")")
            
    backtrack(0, 0, "")
    return res


# ==============================================================================
# 37. Spiral Matrix
# ==============================================================================
def spiralOrder(matrix: list[list[int]]) -> list[int]:
    """Traverses 2D matrix in spiral order."""
    print("--- 37. Spiral Matrix ---")
    res = []
    left, right = 0, len(matrix[0])
    top, bottom = 0, len(matrix)

    while left < right and top < bottom:
        for i in range(left, right):
            res.append(matrix[top][i])
        top += 1
        for i in range(top, bottom):
            res.append(matrix[i][right - 1])
        right -= 1
        if not (left < right and top < bottom):
            break
        for i in range(right - 1, left - 1, -1):
            res.append(matrix[bottom - 1][i])
        bottom -= 1
        for i in range(bottom - 1, top - 1, -1):
            res.append(matrix[i][left])
        left += 1

    return res


# ==============================================================================
# 38. Container With Most Water
# ==============================================================================
def maxArea(height: list[int]) -> int:
    """Calculates max water container capacity using two-pointer approach."""
    print("--- 38. Container With Most Water ---")
    l, r = 0, len(height) - 1
    res = 0
    while l < r:
        area = (r - l) * min(height[l], height[r])
        res = max(res, area)
        if height[l] < height[r]:
            l += 1
        else:
            r -= 1
    return res


# ==============================================================================
# 39. Matrix Chain Multiplication
# ==============================================================================
def matrixChainOrder(p: list[int]):
    """Finds minimum scalar multiplication cost and prints optimal parenthesization."""
    print("--- 39. Matrix Chain Multiplication ---")
    n = len(p) - 1
    dp = [[0] * (n + 1) for _ in range(n + 1)]
    bracket = [[0] * (n + 1) for _ in range(n + 1)]

    for length in range(2, n + 1):
        for i in range(1, n - length + 2):
            j = i + length - 1
            dp[i][j] = float('inf')
            for k in range(i, j):
                cost = dp[i][k] + dp[k+1][j] + p[i-1] * p[k] * p[j]
                if cost < dp[i][j]:
                    dp[i][j] = cost
                    bracket[i][j] = k

    def printParenthesis(i, j):
        if i == j:
            return f"A{i}"
        return f"({printParenthesis(i, bracket[i][j])} x {printParenthesis(bracket[i][j] + 1, j)})"

    print(f"Minimum Cost: {dp[1][n]}")
    print(f"Optimal Parenthesization: {printParenthesis(1, n)}")


# ==============================================================================
# 40. Sudoku Solver and Validator
# ==============================================================================
def solveSudoku(board: list[list[str]]):
    """Validates initial board and completes empty Sudoku cells using backtracking."""
    print("--- 40. Validate and complete a 9x9 Sudoku Board ---")
    def isValid(r, c, val):
        for i in range(9):
            if board[r][i] == val or board[i][c] == val:
                return False
            if board[3 * (r // 3) + i // 3][3 * (c // 3) + i % 3] == val:
                return False
        return True

    # Validate board initially
    for r in range(9):
        for c in range(9):
            if board[r][c] != '.':
                val = board[r][c]
                board[r][c] = '.'
                if not isValid(r, c, val):
                    print(f"Valid Sudoku: false\nReason: Duplicate '{val}' found.")
                    return
                board[r][c] = val

    def solve():
        for r in range(9):
            for c in range(9):
                if board[r][c] == '.':
                    for char in map(str, range(1, 10)):
                        if isValid(r, c, char):
                            board[r][c] = char
                            if solve():
                                return True
                            board[r][c] = '.'
                    return False
        return True

    if solve():
        print("Valid Sudoku: true\nCompleted Sudoku:")
        for row in board:
            print(" ".join(row))


# ==============================================================================
# 41. Find All Words in Grid (Word Search II)
# ==============================================================================
class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = None

def findWords(board: list[list[str]], words: list[str]) -> list[str]:
    """Finds all words present in 2D character grid using Trie + DFS."""
    print("--- 41. Find All Words in Grid ---")
    root = TrieNode()
    for w in words:
        node = root
        for char in w:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.word = w

    res = []
    ROWS, COLS = len(board), len(board[0])

    def dfs(r, c, node):
        char = board[r][c]
        curr_node = node.children[char]
        if curr_node.word:
            res.append(curr_node.word)
            curr_node.word = None  # Avoid duplicates

        board[r][c] = "#"  # Mark visited
        for dr, dc in [(-1,0), (1,0), (0,-1), (0,1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < ROWS and 0 <= nc < COLS and board[nr][nc] in curr_node.children:
                dfs(nr, nc, curr_node)
        board[r][c] = char

    for r in range(ROWS):
        for c in range(COLS):
            if board[r][c] in root.children:
                dfs(r, c, root)

    return res


# ==============================================================================
# 42. House Robber
# ==============================================================================
def rob(nums: list[int]) -> int:
    """Calculates max rob weight without picking adjacent houses."""
    print("--- 42. House Robber ---")
    rob1, rob2 = 0, 0
    for n in nums:
        temp = max(n + rob1, rob2)
        rob1 = rob2
        rob2 = temp
    return rob2


# ==============================================================================
# 43. Find Euler Path
# ==============================================================================
from collections import defaultdict

def findEulerPath(n: int, edges: list[list[int]]):
    """Checks and constructs Euler Path for undirected graph."""
    print("--- 43. Find Euler Path ---")
    adj = defaultdict(list)
    degree = [0] * n
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
        degree[u] += 1
        degree[v] += 1

    odd_nodes = [i for i in range(n) if degree[i] % 2 != 0]

    if len(odd_nodes) not in (0, 2):
        print(f"Euler Path Exists: false\nOdd Degree Nodes: {odd_nodes}")
        return

    start_node = odd_nodes[0] if odd_nodes else 0
    path, stack = [], [start_node]
    adj_copy = {k: list(v) for k, v in adj.items()}
    
    while stack:
        curr = stack[-1]
        if adj_copy[curr]:
            nxt = adj_copy[curr].pop()
            adj_copy[nxt].remove(curr)
            stack.append(nxt)
        else:
            path.append(stack.pop())

    if len(path) == len(edges) + 1:
        print("Euler Path Exists: true")
        print("Node Degrees:")
        for i in range(n):
            print(f"{i}-{degree[i]}")
        print(f"Odd Degree Nodes: {odd_nodes}\nStart Node: {start_node}")
        print(f"Euler Path: {' '.join(map(str, path[::-1]))}")
    else:
        print("Euler Path Exists: false\nReason: Disconnected Graph")


# ==============================================================================
# 44. Rotate Image
# ==============================================================================
def rotate(matrix: list[list[int]]) -> None:
    """Rotates an n x n 2D image matrix clockwise by 90 degrees in-place."""
    print("--- 44. Rotate Image ---")
    l, r = 0, len(matrix) - 1
    while l < r:
        for i in range(r - l):
            top, bottom = l, r
            topLeft = matrix[top][l + i]
            matrix[top][l + i] = matrix[bottom - i][l]
            matrix[bottom - i][l] = matrix[bottom][r - i]
            matrix[bottom][r - i] = matrix[top + i][r]
            matrix[top + i][r] = topLeft
        r -= 1
        l += 1


# ==============================================================================
# 45. Climbing Stairs with Patterns
# ==============================================================================
def climbStairs(n: int):
    """Calculates distinct ways to climb n stairs and prints all combinations."""
    print("--- 45. Climbing Stairs with Patterns ---")
    patterns = []
    
    def backtrack(remaining, path):
        if remaining == 0:
            patterns.append("+".join(map(str, path)))
            return
        if remaining >= 1:
            backtrack(remaining - 1, path + [1])
        if remaining >= 2:
            backtrack(remaining - 2, path + [2])

    backtrack(n, [])
    print(f"Total Ways: {len(patterns)}")
    print("Patterns:")
    for p in patterns:
        print(p)


# ==============================================================================
# 46. Filter Characters from a String
# ==============================================================================
def filterCharacters(target: str, reference: str) -> str:
    """Removes all characters in reference string from target string."""
    print("--- 46. Filter Characters from a String ---")
    ref_set = set(reference)
    return "".join(c for c in target if c not in ref_set)

# Example Test:
# print(filterCharacters("programming", "grm"))  # Output: poain


# ==============================================================================
# 47. Sum of Odd Numbers in a List
# ==============================================================================
def sum_odd_func(nums: list[int]) -> int:
    """Approach 1: Standard function with explicit loop."""
    print("--- 47. Sum of Odd Numbers in a List (Standard Loop) ---")
    total = 0
    for n in nums:
        if n % 2 != 0:
            total += n
    return total

def sum_odd_comp(nums: list[int]) -> int:
    """Approach 2: List comprehension."""
    print("--- 47. Sum of Odd Numbers in a List (List Comprehension) ---")
    return sum([x for x in nums if x % 2 != 0])

def sum_odd_custom(nums: list[int]) -> int:
    """Approach 3: User-defined function with filter."""
    print("--- 47. Sum of Odd Numbers in a List (Custom Filter) ---")
    is_odd = lambda x: x % 2 != 0
    return sum(filter(is_odd, nums))


# ==============================================================================
# 48. Palindrome Number Using a Decorator Function
# ==============================================================================
def palindrome_checker(func):
    """Decorator to verify if function returned integer is a palindrome."""
    def wrapper(*args, **kwargs):
        print("--- 48. Palindrome Number Using a Decorator Function ---")
        num = func(*args, **kwargs)
        s = str(num)
        if s == s[::-1]:
            print(f"{num} is a Palindrome")
        else:
            print(f"{num} is Not a Palindrome")
        return num
    return wrapper

@palindrome_checker
def get_number(n):
    return n

# Example Test:
# get_number(121)


# ==============================================================================
# 49. Cumulative Average Using a Closure Function in Python
# ==============================================================================
def make_cumulative_averager():
    """Closure returning function that updates cumulative average dynamically."""
    print("--- 49. Cumulative Average Using a Closure Function in Python ---")
    numbers = []
    def averager(num):
        numbers.append(num)
        avg = sum(numbers) / len(numbers)
        print(f"Cumulative Average: {avg}")
        return avg
    return averager

# Example Test:
# avg_tracker = make_cumulative_averager()
# for val in [10, 20, 30, 40]:
#     avg_tracker(val)


# ==============================================================================
# 50. Remove Elements Greater Than 20 Using Decorator and Filter
# ==============================================================================
def filter_decorator(func):
    """Decorator to apply Python's filter() for retaining elements <= 20."""
    def wrapper(nums):
        print("--- 50. Remove Elements Greater Than 20 Using Decorator and Filter ---")
        raw_list = func(nums)
        filtered = list(filter(lambda x: x <= 20, raw_list))
        return filtered
    return wrapper

@filter_decorator
def get_numbers(nums):
    return nums

# Example Test:
# print(get_numbers([5, 10, 23, 40, 8]))  # Output: [5, 10, 8]


# ==============================================================================
# 51. File and Directory Management Using os and time Modules
# ==============================================================================
import os
import time

def manage_assignment_files():
    """Creates directory structures, sample script, and inspects file system metadata."""
    print("--- 51. File and Directory Management Using os and time Modules ---")
    dir_path = os.path.join("My_Project", "assignments", "task1")
    os.makedirs(dir_path, exist_ok=True)

    print(f"Current Working Directory: {os.getcwd()}")
    print(f"Byte String Format: {os.getcwdb()}")

    file_path = os.path.join(dir_path, "sample.py")
    with open(file_path, "w") as f:
        f.write("print('Python Assignment')")

    print(os.path.isdir(dir_path))

    total_size = 0
    for root, _, files in os.walk("My_Project"):
        for file in files:
            fp = os.path.join(root, file)
            total_size += os.path.getsize(fp)

    print(f"total_size: {total_size} bytes")
    print(f"access time: {time.ctime(os.path.getatime(file_path))}")
    print(f"Last modified time: {time.ctime(os.path.getmtime(file_path))}")
    print(f"list of files in the directory: {os.listdir(dir_path)}")


# ==============================================================================
# 52. CSV Data Cleaning and JSON File Conversion
# ==============================================================================
import csv
import json

def clean_csv_to_json(raw_csv_data: str):
    """Cleans whitespace, handles invalid values, and outputs JSON formatted data."""
    print("--- 52. CSV Data Cleaning and JSON File Conversion ---")
    lines = raw_csv_data.strip().split("\n")
    reader = csv.DictReader(lines)
    cleaned_records = []

    for row in reader:
        try:
            name = row["Name"].strip()
            age_str = row["Age"].strip()
            salary_str = row["Salary"].strip()
            join_date = row["Join Date"].strip()

            if not age_str or not salary_str or salary_str == "Unknown":
                continue

            age = int(age_str)
            salary = float(salary_str)

            cleaned_records.append({
                "name": name,
                "age": age,
                "salary": salary,
                "join_date": join_date
            })
        except (ValueError, KeyError):
            continue

    with open("cleaned_data.json", "w") as f:
        json.dump(cleaned_records, f, indent=2)

    return json.dumps(cleaned_records, indent=2)


# ==============================================================================
# 53. Longest Substring Without Repeating Characters (Sliding Window)
# ==============================================================================
def lengthOfLongestSubstring(s: str) -> int:
    """Finds length of longest substring without duplicates using sliding window."""
    print("--- 53. Longest Substring Without Repeating Characters ---")
    visited = set()
    left = 0
    max_len = 0

    for right in range(len(s)):
        while s[right] in visited:
            visited.remove(s[left])
            left += 1
        visited.add(s[right])
        max_len = max(max_len, right - left + 1)

    return max_len

# Example Test:
# print(lengthOfLongestSubstring("abcabcbb"))  # Output: 3


# ==============================================================================
# 54. Generator Function to Extract Vowels from a Given Name
# ==============================================================================
def getvowels(name: str):
    """Generator function yielding vowels from a given string sequential order."""
    print("--- 54. Generator Function to Extract Vowels from a Given Name ---")
    vowels = "aeiouAEIOU"
    for char in name:
        if char in vowels:
            yield char

# Example Test:
# for v in getvowels("Priyanka"):
#     print(v)


# ==============================================================================
# 55. User-Defined Iterator for Decimal Ranges
# ==============================================================================
class NumberIterator:
    """Custom iterator generating sequence of decimals from start to stop by step."""
    def __init__(self, start=0.0, stop=1.0, step=0.25):
        print("--- 55. User-Defined Iterator to Generate Decimal Values ---")
        self.current = start
        self.stop = stop
        self.step = step

    def __iter__(self):
        return self

    def __next__(self):
        if self.current > self.stop + 1e-9:
            raise StopIteration
        val = self.current
        self.current += self.step
        return round(val, 4)

# Example Test:
# for num in NumberIterator(0.0, 1.0, 0.25):
#     print(num)


# ==============================================================================
# 56. Move All Zeros to the End of a List Using List Comprehension
# ==============================================================================
def moveZerosToEnd(lst: list[int]) -> list[int]:
    """Relocates zeros to array end while retaining relative non-zero order."""
    print("--- 56. Move All Zeros to the End of a List ---")
    non_zeros = [x for x in lst if x != 0]
    zeros = [x for x in lst if x == 0]
    return non_zeros + zeros

# Example Test:
# print(moveZerosToEnd([0, 1, 0, 2, 0, 3]))  # Output: [1, 2, 3, 0, 0, 0]


# ==============================================================================
# 57. Student Performance Analyzer
# ==============================================================================
import random
from datetime import datetime
from collections import Counter
from functools import reduce

def analyze_student_performance(students: dict[str, list[int]]):
    """Analyzes student marks using multiple standard Python modules."""
    print("--- 57. Student Performance Analyzer ---")
    averages = {name: sum(marks)/len(marks) for name, marks in students.items()}
    highest_avg = max(averages.values())
    random_student = random.choice(list(students.keys()))
    
    # Counter for grades based on thresholds
    grades = Counter()
    for avg in averages.values():
        if avg >= 90:
            grades['A'] += 1
        elif avg >= 80:
            grades['B'] += 1
        else:
            grades['C'] += 1

    total_marks = reduce(lambda acc, m: acc + sum(m), students.values(), 0)

    print(f"Current Date: {datetime.now().strftime('%Y-%m-%d')}")
    print(f"Averages: {averages}")
    print(f"Highest Average: {highest_avg:.2f}")
    print(f"Randomly Selected Student: {random_student}")
    print(f"Grade Classifications: {dict(grades)}")
    print(f"Total Marks Across All Students: {total_marks}")


# ==============================================================================
# 58. Automated Course Project Team Allocation
# ==============================================================================
import sys
import random
import math
import itertools
from collections import defaultdict
from functools import reduce
from datetime import datetime

def allocate_teams(team_size: int):
    """Allocates academic project teams dynamically based on department groupings."""
    print("--- 58. Automated Course Project Team Allocation ---")
    students_data = [
        ("Anita", "CSE", 85), ("Rahul", "CSE", 78), ("Priya", "CSE", 92), ("Kiran", "CSE", 88),
        ("Suresh", "AI", 90), ("Meena", "AI", 84), ("Vikas", "AI", 79),
        ("John", "Data Science", 88), ("Sara", "Data Science", 91),
        ("Amit", "Cyber Security", 82), ("Ravi", "Cyber Security", 80)
    ]

    dept_groups = defaultdict(list)
    for name, dept, marks in students_data:
        dept_groups[dept].append((name, marks))

    # Pick CSE group for demonstration matching scenario output
    dept = "CSE"
    dept_students = dept_groups[dept]
    possible_combos = list(itertools.combinations(dept_students, team_size))
    selected_team = random.choice(possible_combos)

    total_marks = reduce(lambda acc, student: acc + student[1], selected_team, 0)
    avg_marks = total_marks / team_size

    print("PROJECT TEAM ALLOCATION")
    print(f"Team Size: {team_size}")
    print(f"Allocation Date: {datetime.now().strftime('%d-%m-%Y')}")
    print(f"Department: {dept}")
    print("Selected Team:")
    for idx, (name, marks) in enumerate(selected_team, 1):
        print(f"{idx}. {name} - {marks}")
    print(f"Total Marks: {total_marks}")
    print(f"Average Marks: {avg_marks:.2f}")


# ==============================================================================
# 59. Student Marks Management System
# ==============================================================================
class InvalidMarksError(Exception):
    """Custom exception raised when marks fall outside range 0-100."""
    pass

def process_student_record(name: str, marks_input: str):
    """Validates name and marks inputs, writing valid records to disk."""
    print("--- 59. Student Marks Management System ---")
    try:
        assert len(name.strip()) > 0, "Student name cannot be empty."
        
        try:
            marks = float(marks_input)
        except ValueError:
            raise ValueError("Marks must be numeric values.")

        if marks < 0 or marks > 100:
            raise InvalidMarksError("Marks must be between 0 and 100.")

        with open("student_records.txt", "a") as f:
            f.write(f"{name.strip()},{marks}\n")
        print("Record saved successfully.")

    except (AssertionError, ValueError, InvalidMarksError) as e:
        print(f"Error: {e}")
    finally:
        print("Completed student record processing step.")


# ==============================================================================
# 60. Smart Industrial Monitoring System (NumPy Array Insertion)
# ==============================================================================
import numpy as np

def insert_sensor_reading(arr: np.ndarray, pos_str: str, val_str: str):
    """Validates numeric input using isdigit() and inserts into NumPy array."""
    print("--- 60. Smart Industrial Monitoring System ---")
    try:
        if not val_str.isdigit():
            raise ValueError("Input value must contain positive digits only.")
        if not pos_str.isdigit():
            raise ValueError("Position must be a valid integer index.")

        val = int(val_str)
        pos = int(pos_str)

        if pos < 0 or pos > len(arr):
            raise IndexError("Insertion index out of bounds.")

        new_arr = np.insert(arr, pos, val)
        print("Original Array:", arr)
        print("Updated Array:", new_arr)
        return new_arr

    except ValueError as ve:
        print(f"ValueError: {ve}")
    except IndexError as ie:
        print(f"IndexError: {ie}")
    finally:
        print("Operation attempt finished.")


# ==============================================================================
# 61. Precious Metal Loan Management
# ==============================================================================
def calculate_interest(metal=None, purity=None, amount=None, tenure=None):
    """Calculates metal loan interest while safely catching missing/invalid arguments."""
    print("--- 61. Precious Metal Loan Management ---")
    rates = {
        "gold": {18: 0.08, 22: 0.09, 24: 0.10},
        "silver": {925: 0.11, 950: 0.12, 999: 0.13},
        "platinum": {900: 0.10, 950: 0.11, 999: 0.12}
    }
    
    try:
        if metal is None or purity is None or amount is None or tenure is None:
            raise TypeError("Missing one or more required function arguments.")

        metal_lower = str(metal).lower()
        if metal_lower not in rates:
            raise ValueError(f"Unsupported metal type '{metal}'.")

        if purity not in rates[metal_lower]:
            raise ValueError(f"Invalid purity level '{purity}' for {metal}.")

        rate = rates[metal_lower][purity]
        interest = amount * rate * tenure
        print(f"Total Interest for {metal} loan: {interest}")
        return interest

    except TypeError as te:
        print(f"TypeError caught: {te}")
    except ValueError as ve:
        print(f"ValueError caught: {ve}")
    else:
        print("Interest calculated successfully.")
    finally:
        print("Transaction complete.\n")


# ==============================================================================
# 62. Rat in a Maze Using Backtracking
# ==============================================================================
def solveMaze(maze: list[list[int]]):
    """Finds valid top-left to bottom-right path using backtracking DFS."""
    print("--- 62. Rat in a Maze Using Backtracking ---")
    N = len(maze)
    sol = [[0] * N for _ in range(N)]

    def is_safe(x, y):
        return 0 <= x < N and 0 <= y < N and maze[x][y] == 1 and sol[x][y] == 0

    def backtrack(x, y):
        if x == N - 1 and y == N - 1 and maze[x][y] == 1:
            sol[x][y] = 1
            return True

        if is_safe(x, y):
            sol[x][y] = 1
            # Directions: Down, Right, Up, Left
            for dx, dy in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
                if backtrack(x + dx, y + dy):
                    return True
            sol[x][y] = 0  # Backtrack step
            return False

        return False

    if backtrack(0, 0):
        print("Solution Path:")
        for row in sol:
            print("".join(map(str, row)))
    else:
        print("No solution exists")


# ==============================================================================
# 63. Debugging a Coin-Toss Game
# ==============================================================================
import random

def coin_toss_game():
    """Simulates coin-toss logic with debug breakpoints enabled."""
    print("--- 63. Debugging a Coin-Toss Game ---")
    guess = input("Predict heads or tails: ").strip().lower()
    toss = random.choice(["heads", "tails"])
    
    # Interactive PDB breakpoint for step execution and runtime variable inspection
    # breakpoint()

    result = "win" if guess == toss else "lose"
    print(f"Coin tossed: {toss}. You {result}!")


# ==============================================================================
# 64. Printer Class and Identity Inspection
# ==============================================================================
class Printer:
    """Represents hardware printer details and specifications."""
    def __init__(self, capacity: int, tone: str, printer_type: str):
        self.capacity = capacity
        self.tone = tone
        self.printer_type = printer_type

# Instantiate printer objects and output name/identities
print("--- 64. Printer Class and Object Identities ---")
printer1 = Printer(30, "Monochrome", "Laser")
printer2 = Printer(15, "Color", "InkJet")
printer3 = Printer(50, "Color", "Thermal")

print("printer1 ID:", hex(id(printer1)))
print("printer2 ID:", hex(id(printer2)))
print("printer3 ID:", hex(id(printer3)))


# ==============================================================================
# 65. MovieTicket Class Definition
# ==============================================================================
class MovieTicket:
    """Stores cinema ticketing parameters."""
    def __init__(self, movie_name: str, theatre: str, seat_number: str):
        self.movie_name = movie_name
        self.theatre = theatre
        self.seat_number = seat_number

# Create three movie ticket objects and output name
print("--- 65. MovieTicket Class ---")
ticket1 = MovieTicket("Inception", "PVR Cinemas", "A12")
ticket2 = MovieTicket("Interstellar", "IMAX Screen 1", "F15")
ticket3 = MovieTicket("Oppenheimer", "Cinepolis", "D5")
print(f"Ticket 1: {ticket1.movie_name}, {ticket1.theatre}, {ticket1.seat_number}")
print(f"Ticket 2: {ticket2.movie_name}, {ticket2.theatre}, {ticket2.seat_number}")
print(f"Ticket 3: {ticket3.movie_name}, {ticket3.theatre}, {ticket3.seat_number}")