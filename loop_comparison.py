"""
Python中for循环和while循环的区别与应用场景

这个脚本展示了Python中for循环和while循环的主要区别，
并通过实际例子说明它们各自的适用场景。
"""

print("=" * 50)
print("FOR循环与WHILE循环的区别")
print("=" * 50)

# 1. 基本语法和概念解释
print("\n1. 基本语法和概念")
print("-" * 30)

print("""
FOR循环:
- 用于遍历可迭代对象(如列表、元组、字符串、字典等)
- 循环次数在循环开始前就已确定
- 语法: for 变量 in 可迭代对象:
          # 循环体

WHILE循环:
- 当条件为真时重复执行
- 循环次数取决于条件何时变为假
- 语法: while 条件:
          # 循环体
""")

# 2. 遍历集合的例子
print("\n2. 遍历集合的例子")
print("-" * 30)

# 使用for循环遍历列表
print("\n使用FOR循环遍历列表:")
fruits = ["苹果", "香蕉", "橙子", "葡萄"]
print(f"水果列表: {fruits}")

print("FOR循环输出:")
for fruit in fruits:
    print(f"- {fruit}")

# 使用while循环遍历列表
print("\n使用WHILE循环遍历列表:")
print(f"水果列表: {fruits}")

print("WHILE循环输出:")
i = 0
while i < len(fruits):
    print(f"- {fruits[i]}")
    i += 1  # 不要忘记增加索引，否则会导致无限循环

print("\n比较: FOR循环更简洁，不需要手动管理索引")

# 3. 计数循环的例子
print("\n3. 计数循环的例子")
print("-" * 30)

# 使用for循环计数
print("\n使用FOR循环计数(1到5):")
for i in range(1, 6):
    print(f"计数: {i}")

# 使用while循环计数
print("\n使用WHILE循环计数(1到5):")
count = 1
while count <= 5:
    print(f"计数: {count}")
    count += 1

print("\n比较: 对于确定次数的循环，FOR循环通常更简洁")

# 4. 条件循环的例子
print("\n4. 条件循环的例子")
print("-" * 30)

# 使用while循环处理未知次数的循环
print("\n使用WHILE循环猜数字游戏:")
import random
target = random.randint(1, 10)
guess_count = 0

print("模拟猜数字游戏(1-10)，目标数字是:", target)

# 这里我们只模拟，不实际让用户输入
guesses = [3, 7, 5, target]  # 模拟的猜测序列
guess = None

while guess != target:
    guess = guesses[guess_count]
    guess_count += 1
    print(f"猜测 #{guess_count}: {guess}", end=" ")
    
    if guess < target:
        print("- 太小了!")
    elif guess > target:
        print("- 太大了!")
    else:
        print("- 正确!")

print(f"\n总共猜了 {guess_count} 次")

print("\n比较: 当循环次数不确定时，WHILE循环更适合")

# 5. 无限循环与中断
print("\n5. 无限循环与中断")
print("-" * 30)

print("""
WHILE循环更容易创建无限循环:
while True:
    # 无限执行，直到遇到break语句
    if 某条件:
        break  # 跳出循环

FOR循环也可以使用break:
for item in collection:
    if 某条件:
        break  # 跳出循环
""")

# 6. 实际应用场景
print("\n6. 实际应用场景")
print("-" * 30)

print("""
FOR循环适用场景:
- 遍历已知集合(列表、字典、集合等)
- 执行固定次数的操作
- 处理文件的每一行
- 遍历数据结构(如树、图)

WHILE循环适用场景:
- 不确定循环次数的情况
- 基于条件的循环(如用户输入验证)
- 需要无限循环直到某个条件满足
- 游戏主循环
- 服务器监听循环
""")

# 7. 奇偶数分离示例(对比两种实现)
print("\n7. 奇偶数分离示例")
print("-" * 30)

numbers = [1, 15, 13, 44, 55, 56]
print(f"原始数字列表: {numbers}")

# 使用for循环
even_for = []
odd_for = []
for num in numbers:
    if num % 2 == 0:
        even_for.append(num)
    else:
        odd_for.append(num)

print(f"使用FOR循环 - 偶数: {even_for}, 奇数: {odd_for}")

# 使用while循环(类似while.py中的实现)
numbers_copy = numbers.copy()  # 创建副本以免修改原始列表
even_while = []
odd_while = []
while numbers_copy:  # 当列表非空时循环
    num = numbers_copy.pop()  # 移除并返回最后一个元素
    if num % 2 == 0:
        even_while.append(num)
    else:
        odd_while.append(num)

print(f"使用WHILE循环 - 偶数: {even_while}, 奇数: {odd_while}")
print("注意: WHILE实现改变了元素顺序，因为我们使用了pop()方法")

# 8. 总结
print("\n8. 总结")
print("-" * 30)

print("""
FOR循环:
✓ 更简洁、更易读
✓ 适合已知集合的遍历
✓ 不易出错(不会意外创建无限循环)
✓ Python特有的for-each风格循环

WHILE循环:
✓ 更灵活，可处理更复杂的循环条件
✓ 适合未知循环次数的情况
✓ 在大多数编程语言中都有类似实现
✓ 需要小心避免无限循环

选择建议:
- 默认优先使用FOR循环
- 当不知道循环次数或需要复杂条件控制时使用WHILE循环
""")

print("\n" + "=" * 50)