# JavaScript vs Python 速查表

> 前端开发者快速上手 Python 的对照表

## 📚 基础语法

### 变量声明

```javascript
// JavaScript
const name = "Alice";
let age = 25;
var oldStyle = "deprecated";
```

```python
# Python - 直接赋值，无需声明关键字
name = "Alice"
age = 25
# Python 没有 var/let/const 区分
```

### 数据类型

```javascript
// JavaScript
const str = "hello";
const num = 42;
const float = 3.14;
const bool = true;
const nothing = null;
const undef = undefined;
```

```python
# Python
str_var = "hello"
int_var = 42
float_var = 3.14
bool_var = True  # 注意大写！
nothing = None  # Python 的 null
# Python 没有 undefined
```

### 注释

```javascript
// JavaScript
// 单行注释
/* 多行注释
   可以跨越多行 */
```

```python
# Python
# 单行注释
"""
多行注释
可以跨越多行
"""
# 或者用三个单引号
'''
也可以这样
'''
```

## 📦 数据结构

### 数组 / 列表

```javascript
// JavaScript - Array
const arr = [1, 2, 3, 4, 5];

// 访问元素
console.log(arr[0]); // 1
console.log(arr[arr.length - 1]); // 5

// 添加元素
arr.push(6);
arr.unshift(0);

// 删除元素
arr.pop();
arr.shift();

// 长度
console.log(arr.length);
```

```python
# Python - List
arr = [1, 2, 3, 4, 5]

# 访问元素
print(arr[0])   # 1
print(arr[-1])  # 5 (负索引从后往前！)

# 添加元素
arr.append(6)      # 末尾添加
arr.insert(0, 0)   # 指定位置插入

# 删除元素
arr.pop()          # 删除最后一个
arr.pop(0)         # 删除第一个

# 长度
print(len(arr))    # 使用 len() 函数
```

### 对象 / 字典

```javascript
// JavaScript - Object
const user = {
  name: "Alice",
  age: 25,
  email: "alice@example.com"
};

// 访问属性
console.log(user.name);
console.log(user["age"]);

// 添加/修改属性
user.phone = "123456";

// 删除属性
delete user.email;

// 检查属性是否存在
if ("name" in user) { }
```

```python
# Python - Dictionary
user = {
    "name": "Alice",
    "age": 25,
    "email": "alice@example.com"
}

# 访问属性
print(user["name"])  # 必须用方括号
print(user.get("age"))  # 更安全的方式

# 添加/修改属性
user["phone"] = "123456"

# 删除属性
del user["email"]

# 检查键是否存在
if "name" in user:
    pass
```

### Set（集合）

```javascript
// JavaScript - Set
const set = new Set([1, 2, 3, 3, 4]);
console.log(set); // Set {1, 2, 3, 4}

set.add(5);
set.delete(1);
console.log(set.has(2)); // true
```

```python
# Python - Set
my_set = {1, 2, 3, 3, 4}
print(my_set)  # {1, 2, 3, 4}

my_set.add(5)
my_set.remove(1)
print(2 in my_set)  # True

# 集合操作
a = {1, 2, 3}
b = {3, 4, 5}
print(a | b)  # 并集 {1, 2, 3, 4, 5}
print(a & b)  # 交集 {3}
print(a - b)  # 差集 {1, 2}
```

## 🔄 控制流

### 条件语句

```javascript
// JavaScript
if (x > 0) {
  console.log("positive");
} else if (x < 0) {
  console.log("negative");
} else {
  console.log("zero");
}

// 三元运算符
const result = x > 0 ? "positive" : "negative";
```

```python
# Python - 使用缩进，没有大括号
if x > 0:
    print("positive")
elif x < 0:  # 注意是 elif，不是 else if
    print("negative")
else:
    print("zero")

# 三元运算符
result = "positive" if x > 0 else "negative"
```

### 循环

```javascript
// JavaScript - for 循环
for (let i = 0; i < 5; i++) {
  console.log(i);
}

// for...of (遍历值)
for (const item of array) {
  console.log(item);
}

// for...in (遍历键)
for (const key in object) {
  console.log(key, object[key]);
}

// while
while (condition) {
  // ...
}
```

```python
# Python - for 循环
for i in range(5):  # range(5) 生成 0-4
    print(i)

# 遍历列表
for item in array:
    print(item)

# 遍历字典
for key in dictionary:
    print(key, dictionary[key])

# 或者同时获取键值
for key, value in dictionary.items():
    print(key, value)

# while
while condition:
    # ...
    pass
```

## 🔧 函数

### 函数定义

```javascript
// JavaScript
function greet(name) {
  return `Hello, ${name}!`;
}

// 箭头函数
const greet = (name) => `Hello, ${name}!`;

// 默认参数
function greet(name = "World") {
  return `Hello, ${name}!`;
}
```

```python
# Python
def greet(name):
    return f"Hello, {name}!"

# 默认参数
def greet(name="World"):
    return f"Hello, {name}!"

# lambda 函数（类似箭头函数）
greet = lambda name: f"Hello, {name}!"
```

### 参数处理

```javascript
// JavaScript - 剩余参数
function sum(...numbers) {
  return numbers.reduce((a, b) => a + b, 0);
}

sum(1, 2, 3, 4); // 10
```

```python
# Python - *args 和 **kwargs
def sum_numbers(*numbers):
    return sum(numbers)

sum_numbers(1, 2, 3, 4)  # 10

# **kwargs 接收关键字参数
def print_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print_info(name="Alice", age=25)
```

## 🎨 数组/列表操作

### map / filter / reduce

```javascript
// JavaScript
const numbers = [1, 2, 3, 4, 5];

// map
const doubled = numbers.map(x => x * 2);

// filter
const evens = numbers.filter(x => x % 2 === 0);

// reduce
const sum = numbers.reduce((acc, x) => acc + x, 0);
```

```python
# Python

numbers = [1, 2, 3, 4, 5]

# 列表推导式（推荐！比 map 更 Pythonic）
doubled = [x * 2 for x in numbers]

# 带条件的列表推导式（推荐！比 filter 更 Pythonic）
evens = [x for x in numbers if x % 2 == 0]

# reduce（需要导入）
from functools import reduce
sum_result = reduce(lambda acc, x: acc + x, numbers, 0)

# 但对于求和，直接用内置函数更好
sum_result = sum(numbers)
```

### 其他常用操作

```javascript
// JavaScript
const arr = [1, 2, 3, 4, 5];

// slice
arr.slice(1, 3); // [2, 3]

// concat
[1, 2].concat([3, 4]); // [1, 2, 3, 4]

// includes
arr.includes(3); // true

// find
arr.find(x => x > 3); // 4

// sort
arr.sort((a, b) => b - a); // 降序
```

```python
# Python
arr = [1, 2, 3, 4, 5]

# 切片
arr[1:3]  # [2, 3]
arr[:3]   # 前3个 [1, 2, 3]
arr[3:]   # 从第4个开始 [4, 5]
arr[-2:]  # 最后2个 [4, 5]

# 拼接
[1, 2] + [3, 4]  # [1, 2, 3, 4]

# in 运算符
3 in arr  # True

# 查找
next((x for x in arr if x > 3), None)  # 4

# 排序
sorted(arr, reverse=True)  # 降序 [5, 4, 3, 2, 1]
arr.sort(reverse=True)     # 原地排序
```

## 🏗️ 面向对象

### 类定义

```javascript
// JavaScript
class Person {
  constructor(name, age) {
    this.name = name;
    this.age = age;
  }
  
  greet() {
    return `Hello, I'm ${this.name}`;
  }
  
  static create(name, age) {
    return new Person(name, age);
  }
}

const person = new Person("Alice", 25);
```

```python
# Python
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def greet(self):
        return f"Hello, I'm {self.name}"
    
    @staticmethod
    def create(name, age):
        return Person(name, age)

person = Person("Alice", 25)
```

### 继承

```javascript
// JavaScript
class Student extends Person {
  constructor(name, age, school) {
    super(name, age);
    this.school = school;
  }
  
  study() {
    return `${this.name} is studying`;
  }
}
```

```python
# Python
class Student(Person):
    def __init__(self, name, age, school):
        super().__init__(name, age)
        self.school = school
    
    def study(self):
        return f"{self.name} is studying"
```

## 🔀 异步编程

### Promise / async-await

```javascript
// JavaScript
async function fetchData() {
  const response = await fetch('https://api.example.com/data');
  const data = await response.json();
  return data;
}

fetchData()
  .then(data => console.log(data))
  .catch(err => console.error(err));
```

```python
# Python
import asyncio
import aiohttp

async def fetch_data():
    async with aiohttp.ClientSession() as session:
        async with session.get('https://api.example.com/data') as response:
            data = await response.json()
            return data

# 运行异步函数
asyncio.run(fetch_data())
```

## 📝 字符串操作

```javascript
// JavaScript
const str = "Hello World";

str.toLowerCase();
str.toUpperCase();
str.includes("World");
str.startsWith("Hello");
str.endsWith("World");
str.split(" ");
str.replace("World", "Python");
str.trim();

// 模板字符串
const name = "Alice";
const greeting = `Hello, ${name}!`;
```

```python
# Python
s = "Hello World"

s.lower()
s.upper()
"World" in s  # 使用 in 运算符
s.startswith("Hello")
s.endswith("World")
s.split(" ")
s.replace("World", "Python")
s.strip()  # 去除首尾空格

# f-string（Python 3.6+）
name = "Alice"
greeting = f"Hello, {name}!"

# 或者 format 方法
greeting = "Hello, {}!".format(name)
```

## 🔧 常用工具

### 解构赋值

```javascript
// JavaScript
const [a, b, c] = [1, 2, 3];
const {name, age} = {name: "Alice", age: 25};

// 剩余元素
const [first, ...rest] = [1, 2, 3, 4];
```

```python
# Python
a, b, c = [1, 2, 3]
# 字典解构需要明确指定键
user = {"name": "Alice", "age": 25}
name = user["name"]
age = user["age"]

# 或者使用解包
name, age = user["name"], user["age"]

# 剩余元素
first, *rest = [1, 2, 3, 4]  # first=1, rest=[2,3,4]
```

### 展开运算符

```javascript
// JavaScript
const arr1 = [1, 2, 3];
const arr2 = [...arr1, 4, 5]; // [1, 2, 3, 4, 5]

const obj1 = {a: 1, b: 2};
const obj2 = {...obj1, c: 3}; // {a: 1, b: 2, c: 3}
```

```python
# Python
arr1 = [1, 2, 3]
arr2 = [*arr1, 4, 5]  # [1, 2, 3, 4, 5]

dict1 = {"a": 1, "b": 2}
dict2 = {**dict1, "c": 3}  # {"a": 1, "b": 2, "c": 3}
```

## 💡 关键差异总结

| 特性 | JavaScript | Python |
|------|------------|--------|
| **缩进** | 可选（用于美观） | **必须**（语法要求） |
| **大括号** | 使用 `{}` | 不使用，用缩进 |
| **分号** | 推荐使用 `;` | 不需要 |
| **true/false** | `true`, `false` | `True`, `False`（大写！） |
| **null** | `null`, `undefined` | `None` |
| **数组索引** | `arr[arr.length-1]` | `arr[-1]`（负索引） |
| **字符串** | 单引号/双引号 | 单引号/双引号（习惯用单引号） |
| **模板字符串** | \`Hello ${name}\` | `f"Hello {name}"` |
| **相等比较** | `===` (严格), `==` (宽松) | `==`（类似 `===`） |
| **逻辑运算** | `&&`, `||`, `!` | `and`, `or`, `not` |
| **函数** | `function` / `=>` | `def` / `lambda` |
| **this** | 动态绑定 | Python 用 `self` |

## 🎯 学习建议

1. **利用 JS 基础**：很多概念是相通的，重点关注语法差异
2. **拥抱 Pythonic**：Python 有自己的风格，不要完全照搬 JS 思维
3. **多用内置函数**：Python 标准库非常强大
4. **列表推导式**：比 map/filter 更简洁优雅
5. **注意缩进**：这是 Python 最大的特点，一定要规范

## 下一步

掌握这些对照后，开始实际项目练习！🚀
