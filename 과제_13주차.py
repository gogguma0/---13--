#39
def print_odd_numbers(n):         
    for i in range(0, n+1):
        if i % 2 == 1:     
            print(i)

a = int(input("양수를 입력하세요: "))
print_odd_numbers(a)

#40
def print_multiple3(n):
    if n % 3 == 0:
        print(n)

a = int(input("숫자를 입력하세요: "))
print_multiple3(a)

#41
def max_min(a, b, c, d):
    return max(a, b, c, d), min(a, b, c, d)

n1 = int(input("숫자1 입력: "))
n2 = int(input("숫자2 입력: "))
n3 = int(input("숫자3 입력: "))
n4 = int(input("숫자4 입력: "))

maximum, minimum = max_min(n1, n2, n3, n4)

print("최댓값: ", maximum)
print("최솟값: ", minimum)

#42
def print_odd_numbers(n):         
    for i in range(0, n+1):
        if i % 2 == 1:     
            print(i)

a = int(input("양수를 입력하세요: "))
print_odd_numbers(a)

#43
def fact(n):
    result = 1
    for i in range(1, n+1):
        result = result * i
    return result

num = int(input("0보다 크거나 같은 정수 n 입력: "))
print(fact(num))

#44
def sum(i, j):
    s = 0
    for a in range(2, i+1):
        for b in range(2, j+1):
            if a * b >= 30:
                s = s + (a * b)
    return s

x = int(input("i 입력: "))
y = int(input("j 입력: "))

if x < 2 or x > 9 or y < 2 or y > 9:
    print("2 이상 9 이하만 입력하세요.")
else:
    print(sum(x, y))

#45
def add_list(x):
    s = 0
    for i in x:
        s = s + i
    print(s)

a = [1, 2, 3, 4, 5]
add_list(a)


