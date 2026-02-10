# name = input('please enter your name: ')
# print('hello,', name)



# print(list[int](range(5, 10))) 
# [5, 6, 7, 8, 9]

# print(list(range(0, 10, 3))) 
# [0, 3, 6, 9]

# a = ['Mary', 'had', 'a', 'little', 'lamb']
# for i in range(len(a)):
#     print(i, a[i])

# # 也可以直接换成 enumerate 函数枚举
# for i, v in enumerate(a):
#     print(i, v)

# # 也可以直接换成 zip 组合
# for i, v in zip(range(len(a)), a):
#     print(i, v)

# # 也可以直接换成 zip 组合
# for i, v in zip(range(len(a)), a):
#     print(i, v)

# print(sum(range(4)))
# 6 -> 累加 0 到 3 的值



# for n in range(2, 10):
#     for x in range(2, n):
#         if n % x == 0:
#             print(n, 'equals', x, '*', n//x)
#             break
#         # else:
#         #     print(n, x, 'else is a prime number')
#     else:
#         # 循环中没有找到因子
#         print(n, 'is a prime number')

# for num in range(2, 10):
#     if num % 2 == 0:
#         print("Found an even number", num)
#         continue #继续下一轮循环
#     print("Found an odd number", num)


# class Point:
#     def __init__(self, x: int, y: int):
#         self.x = x
#         self.y = y
        
# def where_is(point: Point):
#     match point:
#         case Point(x=0, y=0):
#             print("Origin")
#         case Point(x=0, y=y):
#             print(f"Y={y}")
#         case Point(x=x, y=0):
#             print(f"X={x}")
#         case Point(x=x, y=y):
#             print(f"X={x}, Y={y}")
#         case _:
#             raise ValueError("Not a point")

# where_is(Point(0, 0))
# where_is(Point(x=0, y=1))
# where_is(Point(x=1, y=0))
# where_is(Point(x=15, y=9))
# where_is(Point(x=15, y='a'))

# def ask_ok(prompt, retries=4, reminder='Please try again!'):
#     while True:
#         reply = input(prompt)
#         if reply in {'y', 'ye', 'yes'}:
#             return True
#         if reply in {'n', 'no', 'nop', 'nope'}:
#             return False
#         retries = retries - 1
#         if retries < 0:
#             raise ValueError('invalid user response')
#         print(reminder)

# ask_ok('Do you really want to quit?')


i = 5

def f(arg=i):
    print(arg)

i = 6
f()