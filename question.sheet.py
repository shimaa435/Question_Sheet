# Write a function called summary(scores) that receives a list of numbers.
# It must return a dictionary with these four keys:
#  'total' → sum of all scores
#  'average' → average (rounded to 1 decimal place)
#  'highest' → the maximum score
#  'lowest' → the minimum score
# Rules: do not use sum(), max(), or min() built-ins. Write the logic yourself.
# The function must return the dict — not print it.
# Test it: summary([70, 85, 90, 60, 95]) should give total=400, average=80.0
def summary(scores):
    total = 0
    for score in scores:
        total += score

    average = round(total / len(scores),1)

    highest = scores[0]
    for score in scores:
        if score > highest:
            highest = score

    lowest = scores[0]
    for score in scores:
        if score < lowest:
            lowest = score
    return{'Total':total,
           'Average':average,
           'Highest':highest,
           'Lowest':lowest}
#result = summary([70,85,90,60,95])
#print(result)
#=================================================
# Write a function called word_count(sentence) that:
#  1. Splits the sentence into words
#  2. Returns a dictionary where each key is a word and the value is how many
#  times it appears
# Example: word_count('the cat sat on the mat the cat')
# → {'the': 3, 'cat': 2, 'sat': 1, 'on': 1, 'mat': 1}
# Bonus: make it case-insensitive so 'The' and 'the' count as the same word.                
def word_count(sentence):
    sentence = sentence.lower()
    words = sentence.split()
    counts = {}
    for word in words:
        if word in counts:
            counts[word] += 1
        else:
            counts[word] = 1
    return counts
result = word_count('the cat sat on the mat the cat')   
#print(result)

result2 = word_count('The Cat the cat')
#print(result2)
#=========================================
# Write a function called safe_read(filename) that: 
#   1. Tries to open and read the file 
#   2. Returns the file content as a string if the file exists 
#   3. If the file does not exist — creates an empty file and returns an empty string 
#   4. If any other unexpected error occurs — returns None and prints the error message 
 
# The function must use try/except with specific exception types (not bare except). 
def safe_read(filename):
    try:
        with open(filename, 'r') as file:
            return file.read()
    except FileNotFoundError:
        with open(filename, 'w') as file:
            pass
        return "" 
    except Exception as e:
        print(e)
        return None
#===================================
#  Design and write a class called Rectangle from scratch. It must have: 
 
#   Attributes:  width, height (both validated — must be positive numbers) 
#   Methods:     area()   → returns width × height 
#                perimeter() → returns 2 × (width + height) 
#                is_square() → returns True if width == height 
#   __str__:     returns  'Rectangle(4 × 6, area=24)' 
#   @property:   width and height — use setters that raise ValueError if <= 0 
 
# No starter code. Design it yourself first (name, attributes, methods) then write.       
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    @property
    def width(self):
        return self._width
    @width.setter
    def width(self, value):
        if value <= 0:
            raise ValueError("Width must be positive number")
        self._width = value

    @property
    def hight(self):
        return self._hight
    @hight.setter
    def hight(self, value):
        if value <= 0:
            raise ValueError('Hight must be positiv number')
        self._hight = value    

    def area(self):
        return self.width * self.height
    
    def perimeter(self):
        return (self.width + self.height) * 2
    
    def is_square(self):
        if self.width == self.height:
            return True
    def __str__(self):
        return f"Rectangle({self.width} x {self.height}, {self.area()})"
#=============================================
# Write a recursive function called sum_digits(n) that returns the sum of all digits 
# in a positive integer. 
# Example: sum_digits(1234) → 10   (1+2+3+4) 
#          sum_digits(9)    → 9 
#          sum_digits(100)  → 1 
# Hint: n % 10 gives the last digit. n // 10 removes the last digit. 
# You must write this recursively — no loops, no str().       
def sum_digits(n):
    if n // 10 == 0:
        return n
    return (n % 10) + sum_digits(n// 10)

#print(sum_digits(12345))
#===================================
# You have a list of student dictionaries. Complete the three tasks below. 
# Each task must be ONE line using a comprehension or lambda + sorted/filter. 
 
# students = [ 
#     {'name': 'Ali',   'grade': 72}, 
#     {'name': 'Sara',  'grade': 91}, 
#     {'name': 'Omar',  'grade': 65}, 
#     {'name': 'Mona',  'grade': 88}, 
# ] 
 
# Task 1: List of names of students who scored above 70 
# Task 2: List of (name, grade) tuples sorted by grade, highest first 
# Task 3: Dict mapping name → 'Pass' or 'Fail' (pass = grade >= 70) 
students = [ 
    {'name': 'Ali',   'grade': 72}, 
    {'name': 'Sara',  'grade': 91}, 
    {'name': 'Omar',  'grade': 65}, 
    {'name': 'Mona',  'grade': 88} ]
task1 = [student ['name'] for student in students if student['grade'] >= 70]
print(task1)
task2 = sorted([(student['name'], student['grade']) for student in students], key= lambda student: student[1], reverse=True)
print(task2)
task3 = {student['name'] : 'Pass'if student['grade'] >= 70 else 'Fail' for student in students }
print(task3)