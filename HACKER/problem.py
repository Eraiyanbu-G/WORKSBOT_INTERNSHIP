a="Hello, World!"
print(a)


n=int(input())

if n%2!=0:
    print("Weird")
elif n>=2 and n<=5:
    print("Not Weird")
elif n>=6 and n<=20:
    print("Weird")
else:
    print("Not Weird")
        


a = int(input())
b = int(input())
add=a+b
dif=a-b
mul=a*b
print(add)
print(dif)
print(mul)


a = int(input())
b = int(input())
c=a//b
d=a/b
print(c)
print(d)


n=int(input())
for i in range(0, n):
    a=i**2
    print(a)
    

def is_leap(year):
    leap = False
    if (year%4==0 and year%100!=0) or year%400==0:
        leap = True
    
    
    return leap

year = int(input())
print(is_leap(year))

if __name__ == '__main__':
    x = int(input())
    y = int(input())
    z = int(input())
    n = int(input())
    
    coordinates = [ [i, j, k] 
    for i in range(x + 1)
        for j in range(y + 1)
            for k in range(z + 1)
                if i + j + k != n
                    ]
    print(coordinates)


if __name__ == '__main__':
    n = int(input())
    arr = list(map(int, input().split()))

    unique_scores = sorted(set(arr), reverse=True)
    runner_up = unique_scores[1]

    print(runner_up)

