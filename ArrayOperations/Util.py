def maxValue(a):
    max = a[0]
    for x in a:
        if x > max:
            max = x
    print(max)

def minValue(a):
    min = a[0]
    for x in a:
        if x < min:
            min = x
    print(min)

def sumValue(a):
    sum = 0
    for x in a:
        sum += x
    print(sum)

def evenValue(a):
    even = 0
    for x in a:
        if x % 2 == 0:
            even += 1
    print(even)

def oddValue(a):
    odd = 0
    for x in a:
        if x % 2 == 1:
            odd += 1
    print(odd)

def reverseList(a):
    left= 0
    right = len(a)-1
    while left < right:
        swap = a[left]
        a[left] = a[right]
        a[right] = swap
        left += 1
        right -= 1
    print(a)
