"""
流程控制语句
1、if条件判断:if / if...else / if...elif...else

2、match模式匹配：match...case(适用变量是固定值时)

3、循环
while: while 条件表达式：
                 循环体语句1
                 ...
for(轮询遍历)：for 元素 in 待处理数据集:
                 循环体代码
            else:
嵌套循环：for 元素 in 待处理数据集1:
            循环体代码1
            循环体代码2
            ...
            for 元素 in 待处理数据集2:
                循环体代码1
                ...

4、range语句（生成指定规则的数字序列）：
    range(end)：获取一个从0开始，到end结束的数字序列
    range（start，end）：从start开始，到end结束
    range（start，end，step）：从start开始，到end结束，step步长

5、print("*" , end="" ) end表示每一次输出以什么结尾
"""



# 打印 8×8 国际象棋棋盘
# for i in range(1 , 9):
#     for j in range(1 , 9):
#         if (i + j) % 2 == 0:
#             print("x" , end="\t")
#         else:
#             print("o" , end="\t")
#     print()


# 数字金字塔
# m = int(input("输入数字："))
# for i in range(1 , m+1):
#     for j in range(0 , i):
#         print(f"{j + 1}" , end="\t")
#     print()


# m = int(input("输入直角边边长："))
# for i in range(1 , m+1):
#     for j in range(1 , i+1):
#         print("*" , end="\t")
#     print()


# #九九乘法表
# for i in range(1,10):
#     for j in range(1,i+1):
#         print(f"{j} x {i} = {j * i}", end="\t")
#     print()


# m = int(input("输入长："))
# n = int(input("输入宽："))
# for i in range(n):
#     for j in range(m):
#         print("* ", end="")
#     print()


# range(1,100,2)
# sum = 0
# for i in range(1,100,2) :
#         sum += i
# print("1-100的奇数之和：" , sum)


# all = input("输入字符串：")
# for e in all :
#     print(f"{e}")
# else:
#     print("end")


# i = 1
# total = 0
# while i <= 100 :
#     if i % 2 == 0 :
#         total = total + i
#     i += 1
# print(f"1-100的偶数之和：{total}")


# i = 0
# while i < 10 :
#     print("python")
#     i += 1


#简单游戏指令系统
#
# a = float(input("输入数字1："))
# b = float(input("输入数字2："))
# oper = input("输入运算符：")
# match oper:
#     case "+":
#         print(f"{a + b}")
#     case "-":
#         print(f"{a - b}")
#     case "*":
#         print(f"{a * b}")
#     case "/" if b != 0:
#         print(f"{a / b}")
#     case _:
#         print("!")


# a=input("输入：")
# if int(a) > 30 :
#     print("yes")


# ok_name = 18888888888
# ok_password = 666888
# name = input("账号：")
# password = input("密码：")
# if name == ok_name and password == ok_password :
#     print("登陆成功")
# else:
#     print("账号或密码错误")


# year = in
# t(input("请输入年份："))
# if (year % 100 != 0 and year % 4 == 0) or (year % 400 == 0) :
#     print("该年是闰年")
# else:
#     print("该年是平年")


# num = int(input("请输入数字："))
# if num > 0 :
#     print(f"{num}为正数")
# elif num == 0:
#     print(f"{num}为0")
# else:
#     print(f"{num}为负数")


# a=int(input("边长："))
# b=int(input("边长："))
# c=int(input("边长："))
# if a + b > c and a + c > b and b + c > a :
#     if a == b == c :
#         print(f"{a} {b} {c} 等边")
#     elif a == b or a == c or b == c :
#         print(f"{a} {b} {c} 等腰")
#     elif a != b != c :
#         print(f"{a} {b} {c} 普通")
# else:
#     print(f"{a} {b} {c} 不是三角形")
