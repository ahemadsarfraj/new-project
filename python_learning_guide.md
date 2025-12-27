# Python Learning Guide for Freshers (Hinglish)

Agar aap bilkul shuru se Python seekhna chahte hain, toh yeh guide aapke liye hai. Python ek bohot hi aasaan aur powerful language hai.

## 1. Python Kya Hai? (What is Python?)
Python ek high-level programming language hai. Iska syntax (likhne ka tareeka) bilkul English jaisa simple hai. Isiliye freshers ke liye yeh best language maani jaati hai.
**Use Cases:** Web Development, Data Science, AI/ML, Automation.

---

## 2. Pehla Code: Hello World
Programming ki duniya mein sabse pehle hum screen par kuch print karwate hain.

```python
print("Hello, World!")
```
*   `print()` ek function hai jo bracket ke andar likhi cheez ko screen par dikhata hai.
*   Text ko humesha quotes `""` ya `''` ke andar likhte hain.

---

## 3. Variables (Container)
Variables ka matlab hota hai data ko store karne wala dibba.

```python
name = "Rahul"
age = 22
height = 5.9

print(name)
print(age)
```
*   Yahan `name`, `age`, aur `height` variables hain.
*   Python mein type batane ki zarurat nahi hoti (jaise `int` ya `string`), yeh khud samajh leta hai.

---

## 4. Data Types (Data ke prakar)
*   **String (str):** Text, e.g., `"Hello"`
*   **Integer (int):** Poore numbers, e.g., `10`, `500`
*   **Float:** Point wale numbers, e.g., `10.5`, `3.14`
*   **Boolean:** Sach ya jhoot, e.g., `True`, `False`

---

## 5. User se Input Lena
Agar aap chahte hain ki user keyboard se kuch type kare:

```python
name = input("Apna naam batayein: ")
print("Hello " + name)
```

---

## 6. Conditions (If / Else)
Decision lene ke liye hum `if` aur `else` ka use karte hain.

```python
age = 18

if age >= 18:
    print("Aap vote de sakte hain.")
else:
    print("Aap abhi vote nahi de sakte.")
```
*   **Note:** Python mein `{}` ki jagah indentation (spaces) ka use hota hai. `print` line `if` se thoda aage (Tab space) honi chahiye.

---

## 7. Loops (Bar-bar repeat karna)
Agar kaam ko repeat karna ho toh loops use karte hain.

**For Loop:**
```python
# 0 se 4 tak ginti print karega
for i in range(5):
    print(i) 
```

**While Loop:**
```python
count = 0
while count < 5:
    print(count)
    count = count + 1
```

---

## 8. Lists (Ek list mein bohot saara data)
```python
fruits = ["Apple", "Banana", "Mango"]
print(fruits[0])  # Pehla item (Apple)
print(fruits[1])  # Doosra item (Banana)

fruits.append("Orange") # Naya item add karo
```

---

## 9. Functions (Code ke tukde)
Code ko baar-baar likhne se bachne ke liye functions banate hain.

```python
def greet(name):
    print("Namaste " + name)

greet("Amit")
greet("Priya")
```

---

## Practice Project: Simple Calculator
Ise try karein:

```python
num1 = int(input("Pehla number dalein: "))
num2 = int(input("Doosra number dalein: "))

operation = input("Kya karna hai? (+, -, *, /): ")

if operation == "+":
    print(num1 + num2)
elif operation == "-":
    print(num1 - num2)
elif operation == "*":
    print(num1 * num2)
elif operation == "/":
    print(num1 / num2)
else:
    print("Galat input!")
```

---

**Tip:** Rozana thoda code likhein aur run karke dekhein. Errors se mat ghabrayein, errors hi sikhate hain!
