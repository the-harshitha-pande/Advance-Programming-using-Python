# 1. Single Number
def singleNumber(nums):
    count = {}

    for n in nums:
        count[n] = count.get(n, 0) + 1

    for n in count:
        if count[n] == 1:
            return n

print("1.", singleNumber([4, 1, 2, 1, 2]))


# 2. Find Palindromes in a Range
def findPalindromes(m, n):
    result = []

    for x in range(m, n + 1):
        if str(x) == str(x)[::-1]:
            result.append(x)

    return result

print("2.", findPalindromes(10, 50))


# 3. Regular Expression Matching
import re

def isMatch(s, pattern):
    if re.fullmatch(pattern, s):
        return True
    return False

print("3.", isMatch("abcd", ".*"))


# 4. Decode Ways
def decodeWays(s):
    result = []

    def solve(i, word):
        if i == len(s):
            result.append(word)
            return

        if s[i] != '0':
            solve(i + 1, word + chr(int(s[i]) + 64))

        if i + 1 < len(s):
            num = int(s[i:i+2])

            if 10 <= num <= 26:
                solve(i + 2, word + chr(num + 64))

    solve(0, "")

    print("Total ways:", len(result))

    for word in result:
        print(word)

decodeWays("226")


# 5. Balanced Binary Tree
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def isBalanced(root):
    def height(node):
        if node is None:
            return 0

        left = height(node.left)
        right = height(node.right)

        if left == -1 or right == -1:
            return -1

        if abs(left - right) > 1:
            return -1

        return max(left, right) + 1

    return height(root) != -1

root = TreeNode(1, TreeNode(2), TreeNode(3))
print("5.", isBalanced(root))


# 6. Reverse Integer
def reverse(x):
    sign = -1 if x < 0 else 1

    ans = int(str(abs(x))[::-1]) * sign

    if ans < -2**31 or ans > 2**31 - 1:
        return 0

    return ans

print("6.", reverse(-123))


# 7. Minimize Maximum Consecutive Zeros
from itertools import combinations

def minimizeZeroBlocks(L, K):
    best = L
    answers = []

    for positions in combinations(range(L), K):
        s = ['0'] * L

        for p in positions:
            s[p] = '1'

        s = ''.join(s)

        longest = max(len(block) for block in s.split('1'))

        print(s, "max zeros =", longest)

        if longest < best:
            best = longest
            answers = [s]

        elif longest == best:
            answers.append(s)

    print("Optimal strings:", answers)
    print("Minimum longest zero block:", best)

minimizeZeroBlocks(4, 2)


# 8. Merge Triplets
def mergeTriplets(triplets, target):
    result = [0, 0, 0]

    for t in triplets:
        if t[0] <= target[0] and t[1] <= target[1] and t[2] <= target[2]:

            for i in range(3):
                result[i] = max(result[i], t[i])

    return result == target

print("8.", mergeTriplets(
    [[2, 5, 3], [1, 8, 4], [1, 7, 5]],
    [2, 7, 5]
))


# 9. Count and Print Palindromic Substrings
def countPalindromicSubstrings(s):
    result = []

    for i in range(len(s)):

        for start, end in [(i, i), (i, i + 1)]:

            while start >= 0 and end < len(s) and s[start] == s[end]:
                result.append(s[start:end+1])

                start -= 1
                end += 1

    print("Total count:", len(result))

    for word in result:
        print(word)

countPalindromicSubstrings("ababa")


# 10. Kth Smallest Element in BST
def kthSmallest(root, k):
    values = []

    def inorder(node):
        if node:
            inorder(node.left)
            values.append(node.val)
            inorder(node.right)

    inorder(root)

    return values[k - 1]

root = TreeNode(2, TreeNode(1), TreeNode(3))
print("10.", kthSmallest(root, 2))


# 11. Missing Number
def missingNumber(nums):
    n = len(nums)

    total = n * (n + 1) // 2

    return total - sum(nums)

print("11.", missingNumber([3, 0, 1]))


# 12. Coin Change
def coinChange(coins, amount):
    dp = [amount + 1] * (amount + 1)

    dp[0] = 0

    for i in range(1, amount + 1):

        for coin in coins:
            if i >= coin:
                dp[i] = min(dp[i], dp[i - coin] + 1)

    if dp[amount] == amount + 1:
        return -1

    return dp[amount]

print("12.", coinChange([1, 2, 5], 11))


# 13. Cheapest Flights Within K Stops
def findCheapestPrice(n, flights, src, dst, k):
    cost = [float('inf')] * n

    cost[src] = 0

    for i in range(k + 1):
        new_cost = cost.copy()

        for u, v, price in flights:
            if cost[u] != float('inf'):
                new_cost[v] = min(new_cost[v], cost[u] + price)

        cost = new_cost

    if cost[dst] == float('inf'):
        return -1

    return cost[dst]

print("13.", findCheapestPrice(
    4,
    [[0, 1, 100], [1, 2, 100], [2, 3, 200], [1, 3, 600]],
    0, 3, 1
))


# 14. Merge K Sorted Linked Lists
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def make_list(values):
    dummy = ListNode()
    current = dummy

    for value in values:
        current.next = ListNode(value)
        current = current.next

    return dummy.next

def mergeKLists(lists):
    values = []

    for head in lists:
        while head:
            values.append(head.val)
            head = head.next

    values.sort()

    dummy = ListNode()
    current = dummy

    for value in values:
        current.next = ListNode(value)
        current = current.next

    return dummy.next

head = mergeKLists([
    make_list([1, 4, 5]),
    make_list([1, 3, 4]),
    make_list([2, 6])
])

output = []

while head:
    output.append(head.val)
    head = head.next

print("14.", output)


# 15. Reverse Bits (32-bit)
def reverseBits(n):
    result = 0

    for i in range(32):
        result = result * 2 + (n % 2)
        n = n // 2

    return result

print("15.", reverseBits(43261596))


# 16. Separate Letters and Numbers
def separateLettersAndNumbers(s):
    letters = ""
    digits = ""

    for ch in s:
        if ch.isalpha():
            letters += ch

        elif ch.isdigit():
            digits += ch

    return [letters, digits]

print("16.", separateLettersAndNumbers("a1b2c3d4"))


# 17. Merge Intervals
def merge(intervals):
    intervals.sort()
    result = []
    for start, end in intervals:
        if not result or start > result[-1][1]:
            result.append([start, end])
        else:
            result[-1][1] = max(result[-1][1], end)
    return result
print("17.", merge([[1,3],[2,6],[8,10],[15,18]]))


# 18. Maximum Product Subarray
def maxProduct(nums):
    best = nums[0]
    current_max = current_min = 1
    for n in nums:
        if n < 0:
            current_max, current_min = current_min, current_max
        current_max = max(n, current_max * n)
        current_min = min(n, current_min * n)
        best = max(best, current_max)
    return best
print("18.", maxProduct([2,3,-2,4]))


# 19. Minimum Team to Cover Required Skills
def smallestSufficientTeam(req_skills, candidates):
    dp = {frozenset(): []}
    for i, person in enumerate(candidates):
        for skills, team in list(dp.items()):
            new_skills = skills | (set(person) & set(req_skills))
            if new_skills not in dp or len(dp[new_skills]) > len(team) + 1:
                dp[frozenset(new_skills)] = team + [i]
    return dp.get(frozenset(req_skills), [])
print("19.", smallestSufficientTeam(["java","python"], [["java"],["python"],["java","python"]]))


# 20. Word Break - Print All Possible Sentences
def wordBreak(s, wordDict):
    result = []
    def solve(start, words):
        if start == len(s):
            result.append(" ".join(words))
            return
        for word in wordDict:
            if s.startswith(word, start):
                solve(start + len(word), words + [word])
    solve(0, [])
    if result:
        print("Can Segment: true")
        for sentence in result:
            print(sentence)
    else:
        print("Can Segment: false")
wordBreak("catsanddog", ["cat","cats","and","sand","dog"])


# 21. Number of 1 Bits
def hammingWeight(n):
    count = 0
    while n > 0:
        count += n % 2
        n //= 2
    return count
print("21.", hammingWeight(11))


# 22. Midpoint of Line Segment
def midpoint(x1, y1, x2, y2):
    return ((x1+x2)/2, (y1+y2)/2)
print("22.", midpoint(1, 3, 5, 7))


# 23. Sum of Cubes in a Range
def sumOfCubes(a, b):
    total = 0
    for i in range(a, b+1):
        total += i**3
    return total
print("23.", sumOfCubes(4, 9))


# 24. Closest Pair of Points
import math
def closestPair(points):
    smallest = float('inf')
    for i in range(len(points)):
        for j in range(i+1, len(points)):
            d = math.sqrt((points[i][0]-points[j][0])**2 + (points[i][1]-points[j][1])**2)
            smallest = min(smallest, d)
    return smallest
print("24.", closestPair([(0,0), (3,4), (1,1)]))


# 25. Count Trailing Zeros in Binary
def countTrailingZeros(n):
    if n == 0:
        return 0
    count = 0
    while n % 2 == 0:
        count += 1
        n //= 2
    return count
print("25.", countTrailingZeros(8))


# 26. Sum of Unique Elements
def sumUniqueElements(arr):
    total = 0
    for x in arr:
        if arr.count(x) == 1:
            print(x, end=" ")
            total += x
    print("\nSum:", total)
sumUniqueElements([1,2,2,3,4,4])


# 27. Invert Binary Tree
def invertTree(root):
    if root:
        root.left, root.right = invertTree(root.right), invertTree(root.left)
    return root
tree = TreeNode(1, TreeNode(2), TreeNode(3))
invertTree(tree)
print("27. Left child after inversion:", tree.left.val)


# 28. Valid Anagram
def isAnagram(s, t):
    return sorted(s) == sorted(t)
print("28.", isAnagram("anagram", "nagaram"))


# 29. Happy Number
def isHappy(n):
    seen = set()
    while n != 1 and n not in seen:
        seen.add(n)
        total = 0
        for digit in str(n):
            total += int(digit) ** 2
        n = total
    return n == 1
print("29.", isHappy(19))


# 30. Set Matrix Zeroes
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
    return matrix
print("30.", setZeroes([[1,1,1],[1,0,1],[1,1,1]]))


# 31. Card Probability Calculator
def analyzeCards(cards):
    total = len(cards)
    aces = faces = red = black = 0
    for card in cards:
        rank, suit = card[:-1], card[-1]
        if rank == "A": aces += 1
        if rank in ["J","Q","K"]: faces += 1
        if suit in ["H","D"]: red += 1
        if suit in ["C","S"]: black += 1
    print("P(Ace):", aces/total)
    print("P(Face):", faces/total)
    print("P(Red):", red/total)
    print("P(Black):", black/total)
    print("Most frequent:", max([("Ace",aces),("Face",faces),("Red",red)], key=lambda x:x[1])[0])
analyzeCards(["AH","KD","2C","JS"])


# 32. Toggle K-th Bit (k starts at 1)
def toggleKthBit(n, k):
    return n ^ (1 << (k-1))
print("32.", toggleKthBit(5, 1))


# 33. Plus One
def plusOne(digits):
    number = int("".join(map(str, digits)))
    return list(map(int, str(number + 1)))
print("33.", plusOne([1,2,9]))


# 34. Replace Substring Characters with Previous Letter
def transformSubstring(s, sub):
    changed = ""
    for ch in sub:
        if ch == 'a':
            changed += 'z'
        else:
            changed += chr(ord(ch)-1)
    return s.replace(sub, changed, 1)
print("34.", transformSubstring("hackerrank", "hack"))


# 35. Trapping Rain Water
def trap(height):
    water = 0
    for i in range(1, len(height)-1):
        left = max(height[:i])
        right = max(height[i+1:])
        water += max(0, min(left, right)-height[i])
    return water
print("35.", trap([0,1,0,2,1,0,1,3,2,1,2,1]))


# 36. Generate Parentheses
def generateParenthesis(n):
    result = []
    def make(open_count, close_count, text):
        if len(text) == 2*n:
            result.append(text)
            return
        if open_count < n:
            make(open_count+1, close_count, text+"(")
        if close_count < open_count:
            make(open_count, close_count+1, text+")")
    make(0, 0, "")
    return result
print("36.", generateParenthesis(3))


# 37. Spiral Matrix
def spiralOrder(matrix):
    result = []
    while matrix:
        result += matrix.pop(0)
        if matrix and matrix[0]:
            for row in matrix:
                result.append(row.pop())
        if matrix:
            result += matrix.pop()[::-1]
        if matrix and matrix[0]:
            for row in matrix[::-1]:
                result.append(row.pop(0))
    return result
print("37.", spiralOrder([[1,2,3],[4,5,6],[7,8,9]]))


# 38. Container With Most Water
def maxArea(height):
    best = 0
    for i in range(len(height)):
        for j in range(i+1, len(height)):
            area = (j-i) * min(height[i], height[j])
            best = max(best, area)
    return best
print("38.", maxArea([1,8,6,2,5,4,8,3,7]))


# 39. Matrix Chain Multiplication - Minimum Cost
def matrixChainOrder(p):
    n = len(p)-1
    dp = [[0]*n for _ in range(n)]
    for length in range(2, n+1):
        for i in range(n-length+1):
            j = i+length-1
            dp[i][j] = float('inf')
            for k in range(i, j):
                cost = dp[i][k] + dp[k+1][j] + p[i]*p[k+1]*p[j+1]
                dp[i][j] = min(dp[i][j], cost)
    print("Minimum Cost:", dp[0][n-1])
matrixChainOrder([10, 20, 30, 40])


# 40. Sudoku Solver (empty cells are '.')
def solveSudoku(board):
    def valid(r, c, value):
        for i in range(9):
            if board[r][i] == value or board[i][c] == value:
                return False
        box_r, box_c = (r//3)*3, (c//3)*3
        for i in range(box_r, box_r+3):
            for j in range(box_c, box_c+3):
                if board[i][j] == value:
                    return False
        return True
    def solve():
        for r in range(9):
            for c in range(9):
                if board[r][c] == '.':
                    for value in "123456789":
                        if valid(r, c, value):
                            board[r][c] = value
                            if solve():
                                return True
                            board[r][c] = '.'
                    return False
        return True
    if solve():
        for row in board:
            print(" ".join(row))
    else:
        print("No solution")
# Call solveSudoku(board) after defining a 9x9 board.


# 41. Find Words in a Grid
def findWords(board, words):
    rows, cols = len(board), len(board[0])
    found = []
    def search(word, r, c, index, used):
        if index == len(word):
            return True
        if r < 0 or c < 0 or r >= rows or c >= cols:
            return False
        if (r,c) in used or board[r][c] != word[index]:
            return False
        used.add((r,c))
        answer = (search(word,r+1,c,index+1,used) or
                  search(word,r-1,c,index+1,used) or
                  search(word,r,c+1,index+1,used) or
                  search(word,r,c-1,index+1,used))
        used.remove((r,c))
        return answer
    for word in words:
        exists = False
        for r in range(rows):
            for c in range(cols):
                if search(word,r,c,0,set()):
                    exists = True
        if exists:
            found.append(word)
    return found
print("41.", findWords([["o","a","t"],["e","t","a"],["n","h","e"]], ["oat","tea","hat"]))


# 42. House Robber
def rob(nums):
    previous = current = 0
    for money in nums:
        previous, current = current, max(current, previous+money)
    return current
print("42.", rob([2,7,9,3,1]))


# 43. Euler Path in an Undirected Graph
def findEulerPath(n, edges):
    graph = [[] for _ in range(n)]
    degree = [0]*n
    for u,v in edges:
        graph[u].append(v)
        graph[v].append(u)
        degree[u] += 1
        degree[v] += 1
    odd = [i for i in range(n) if degree[i] % 2 == 1]
    if len(odd) not in [0,2]:
        print("Euler path does not exist")
        return
    start = odd[0] if odd else next((i for i in range(n) if degree[i]), 0)
    stack = [start]
    path = []
    while stack:
        node = stack[-1]
        if graph[node]:
            nxt = graph[node].pop()
            graph[nxt].remove(node)
            stack.append(nxt)
        else:
            path.append(stack.pop())
    if len(path) == len(edges)+1:
        print("Euler path:", path[::-1])
    else:
        print("Euler path does not exist (disconnected graph)")
findEulerPath(3, [[0,1],[1,2]])


# 44. Rotate Matrix 90 Degrees Clockwise
def rotate(matrix):
    matrix[:] = [list(row) for row in zip(*matrix[::-1])]
    return matrix
print("44.", rotate([[1,2,3],[4,5,6],[7,8,9]]))


# 45. Climbing Stairs - Print Step Patterns
def climbStairs(n):
    patterns = []
    def solve(left, path):
        if left == 0:
            patterns.append(path)
            return
        if left >= 1:
            solve(left-1, path+[1])
        if left >= 2:
            solve(left-2, path+[2])
    solve(n, [])
    print("Total ways:", len(patterns))
    for p in patterns:
        print(p)
climbStairs(3)


# 46. Remove Characters Present in Reference
def filterCharacters(target, reference):
    result = ""
    for ch in target:
        if ch not in reference:
            result += ch
    return result
print("46.", filterCharacters("programming", "grm"))


# 47. Sum of Odd Numbers
def sum_odd_func(nums):
    total = 0
    for n in nums:
        if n % 2 != 0:
            total += n
    return total
print("47.", sum_odd_func([1,2,3,4,5]))


# 48. Palindrome Number Using Decorator
def palindrome_checker(func):
    def wrapper(n):
        value = func(n)
        if str(value) == str(value)[::-1]:
            print(value, "is a Palindrome")
        else:
            print(value, "is Not a Palindrome")
        return value
    return wrapper

@palindrome_checker
def get_number(n):
    return n
get_number(121)


# 49. Cumulative Average Using Closure
def make_cumulative_averager():
    numbers = []
    def average(number):
        numbers.append(number)
        result = sum(numbers)/len(numbers)
        print("Cumulative average:", result)
        return result
    return average
avg = make_cumulative_averager()
for value in [10,20,30,40]:
    avg(value)


# 50. Decorator and Filter: Remove Numbers Greater Than 20
def filter_decorator(func):
    def wrapper(nums):
        values = func(nums)
        return list(filter(lambda x: x <= 20, values))
    return wrapper

@filter_decorator
def get_numbers(nums):
    return nums
print("50.", get_numbers([5,10,23,40,8]))


# 51. File and Directory Management
import os
import time
def manage_assignment_files():
    folder = os.path.join("My_Project", "assignments", "task1")
    os.makedirs(folder, exist_ok=True)
    file_path = os.path.join(folder, "sample.py")
    with open(file_path, "w") as f:
        f.write("print('Python Assignment')")
    print("Current directory:", os.getcwd())
    print("Directory exists:", os.path.isdir(folder))
    print("Files:", os.listdir(folder))
    print("File size:", os.path.getsize(file_path))
    print("Access time:", time.ctime(os.path.getatime(file_path)))
    print("Modified time:", time.ctime(os.path.getmtime(file_path)))
manage_assignment_files()


# 52. CSV Cleaning and JSON Conversion
import csv
import json
def clean_csv_to_json(raw_data):
    rows = list(csv.DictReader(raw_data.strip().splitlines()))
    cleaned = []
    for row in rows:
        try:
            if not row["Age"].strip() or row["Salary"].strip() == "Unknown":
                continue
            cleaned.append({
                "name": row["Name"].strip(),
                "age": int(row["Age"]),
                "salary": float(row["Salary"]),
                "join_date": row["Join Date"].strip()
            })
        except (ValueError, KeyError):
            continue
    with open("cleaned_data.json", "w") as f:
        json.dump(cleaned, f, indent=2)
    return json.dumps(cleaned, indent=2)
sample_csv = "Name,Age,Salary,Join Date\nAsha,22,25000,2024-01-10\nRavi,,Unknown,2024-02-10"
print("52.", clean_csv_to_json(sample_csv))


# 53. Longest Substring Without Repeating Characters
def lengthOfLongestSubstring(s):
    longest = 0
    for i in range(len(s)):
        current = ""
        for j in range(i, len(s)):
            if s[j] in current:
                break
            current += s[j]
            longest = max(longest, len(current))
    return longest
print("53.", lengthOfLongestSubstring("abcabcbb"))


# 54. Generator to Extract Vowels
def getvowels(name):
    for ch in name:
        if ch in "aeiouAEIOU":
            yield ch
print("54.", list(getvowels("Priyanka")))


# 55. User-Defined Iterator for Decimal Numbers
class NumberIterator:
    def __init__(self, start=0.0, stop=1.0, step=0.25):
        self.current = start
        self.stop = stop
        self.step = step
    def __iter__(self):
        return self
    def __next__(self):
        if self.current > self.stop + 0.0000001:
            raise StopIteration
        value = round(self.current, 4)
        self.current += self.step
        return value
print("55.", list(NumberIterator(0, 1, 0.25)))


# 56. Move All Zeros to the End
def moveZerosToEnd(lst):
    result = []
    for x in lst:
        if x != 0:
            result.append(x)
    for x in lst:
        if x == 0:
            result.append(x)
    return result
print("56.", moveZerosToEnd([0,1,0,2,0,3]))


# 57. Student Performance Analyzer
from datetime import datetime
import random
def analyze_student_performance(students):
    averages = {}
    for name, marks in students.items():
        averages[name] = sum(marks)/len(marks)
    grades = {"A":0, "B":0, "C":0}
    for avg in averages.values():
        if avg >= 90: grades["A"] += 1
        elif avg >= 80: grades["B"] += 1
        else: grades["C"] += 1
    print("Date:", datetime.now().strftime("%Y-%m-%d"))
    print("Averages:", averages)
    print("Highest average:", max(averages.values()))
    print("Random student:", random.choice(list(students)))
    print("Grades:", grades)
    print("Total marks:", sum(sum(m) for m in students.values()))
analyze_student_performance({"Asha":[90,85,95], "Ravi":[70,80,75]})


# 58. Automated Course Project Team Allocation
def allocate_teams(team_size):
    students = [("Anita",85),("Rahul",78),("Priya",92),("Kiran",88)]
    team = random.sample(students, team_size)
    total = sum(mark for name, mark in team)
    print("Team size:", team_size)
    print("Date:", datetime.now().strftime("%d-%m-%Y"))
    print("Department: CSE")
    print("Team:", team)
    print("Total marks:", total)
    print("Average marks:", total/team_size)
allocate_teams(2)


# 59. Student Marks Management with Custom Exception
class InvalidMarksError(Exception):
    pass

def process_student_record(name, marks_input):
    try:
        if not name.strip():
            raise ValueError("Name cannot be empty")
        marks = float(marks_input)
        if marks < 0 or marks > 100:
            raise InvalidMarksError("Marks must be between 0 and 100")
        with open("student_records.txt", "a") as f:
            f.write(name + "," + str(marks) + "\n")
        print("Record saved successfully")
    except (ValueError, InvalidMarksError) as e:
        print("Error:", e)
    finally:
        print("Processing completed")
process_student_record("Asha", "85")


# 60. NumPy Array Insertion
import numpy as np
def insert_sensor_reading(arr, position, value):
    position = int(position)
    value = int(value)
    if position < 0 or position > len(arr):
        print("Invalid position")
        return arr
    result = np.insert(arr, position, value)
    print("Original:", arr)
    print("Updated:", result)
    return result
insert_sensor_reading(np.array([10,20,30]), 1, 15)


# 61. Precious Metal Loan Interest
def calculate_interest(metal, purity, amount, tenure):
    rates = {
        "gold": {18:0.08, 22:0.09, 24:0.10},
        "silver": {925:0.11, 950:0.12, 999:0.13},
        "platinum": {900:0.10, 950:0.11, 999:0.12}
    }
    metal = metal.lower()
    if metal not in rates:
        print("Unsupported metal")
        return
    if purity not in rates[metal]:
        print("Invalid purity")
        return
    interest = amount * rates[metal][purity] * tenure
    print("Total interest:", interest)
    return interest
calculate_interest("gold", 22, 10000, 2)


# 62. Rat in a Maze (1 = open, 0 = blocked)
def solveMaze(maze):
    n = len(maze)
    solution = [[0]*n for _ in range(n)]
    def solve(r, c):
        if r == n-1 and c == n-1 and maze[r][c] == 1:
            solution[r][c] = 1
            return True
        if r < 0 or c < 0 or r >= n or c >= n:
            return False
        if maze[r][c] == 0 or solution[r][c] == 1:
            return False
        solution[r][c] = 1
        if solve(r+1,c) or solve(r,c+1) or solve(r-1,c) or solve(r,c-1):
            return True
        solution[r][c] = 0
        return False
    if solve(0,0):
        for row in solution:
            print(row)
    else:
        print("No solution")
solveMaze([[1,1,0],[0,1,1],[0,0,1]])


# 63. Coin Toss Game
def coin_toss_game():
    guess = input("Predict heads or tails: ").lower().strip()
    toss = random.choice(["heads", "tails"])
    print("Coin tossed:", toss)
    if guess == toss:
        print("You win!")
    else:
        print("You lose!")
# Run coin_toss_game() when you want to play.


# 64. Printer Class and Object Identity
class Printer:
    def __init__(self, capacity, tone, printer_type):
        self.capacity = capacity
        self.tone = tone
        self.printer_type = printer_type
printer1 = Printer(30, "Monochrome", "Laser")
printer2 = Printer(15, "Color", "InkJet")
printer3 = Printer(50, "Color", "Thermal")
print("64. Printer IDs:", id(printer1), id(printer2), id(printer3))


# 65. MovieTicket Class
class MovieTicket:
    def __init__(self, movie_name, theatre, seat_number):
        self.movie_name = movie_name
        self.theatre = theatre
        self.seat_number = seat_number
ticket1 = MovieTicket("Inception", "PVR Cinemas", "A12")
ticket2 = MovieTicket("Interstellar", "IMAX Screen 1", "F15")
ticket3 = MovieTicket("Oppenheimer", "Cinepolis", "D5")
for i, ticket in enumerate([ticket1,ticket2,ticket3], 1):
    print("65. Ticket", i, ticket.movie_name, ticket.theatre, ticket.seat_number)