# INHERITANCE IN PYTHON - BEGINNER'S COMPLETE GUIDE

## What is Inheritance?

Inheritance is an **Object-Oriented Programming (OOP)** concept that allows a new class to inherit properties and methods from an existing class.

**Simple Analogy:** 
- A child inherits traits from parents (like genes, features)
- Similarly, a Python class can inherit attributes and methods from another class

---

## Key Terminology

| Term | Definition |
|------|-----------|
| **Parent Class** | The class being inherited from (also called Base Class) |
| **Child Class** | The class that inherits from parent (also called Derived Class) |
| **Method Override** | Child class redefining a parent's method |
| **super()** | Function to call parent's methods from child class |

---

## Basic Syntax

```python
class ParentClass:
    # Parent code here
    pass

class ChildClass(ParentClass):  # Inherits from ParentClass
    # Child code here
    pass
```

---

## 7 Core Concepts to Master

### 1️⃣ BASIC INHERITANCE

The child class automatically gets all parent's properties and methods.

```python
class Animal:
    def __init__(self, name):
        self.name = name
    
    def speak(self):
        return f"{self.name} makes a sound"

class Dog(Animal):
    pass  # Dog inherits everything from Animal

dog = Dog("Buddy")
print(dog.speak())  # Works! Output: Buddy makes a sound
```

**Key Point:** No code in `Dog` class, but it has `speak()` method!

---

### 2️⃣ METHOD OVERRIDE (Polymorphism)

Child class can redefine parent's method with different behavior.

```python
class Animal:
    def speak(self):
        return "Generic animal sound"

class Dog(Animal):
    def speak(self):  # Override parent's speak()
        return "Woof! Woof!"

class Cat(Animal):
    def speak(self):  # Override with different behavior
        return "Meow!"

dog = Dog()
cat = Cat()
print(dog.speak())  # Output: Woof! Woof!
print(cat.speak())  # Output: Meow!
```

**Why:** Each animal speaks differently!

---

### 3️⃣ ADDING NEW METHODS

Child class can have its own methods that parent doesn't have.

```python
class Animal:
    def __init__(self, name):
        self.name = name

class Dog(Animal):
    def fetch(self):  # Only Dog has this
        return f"{self.name} is fetching!"
    
    def bark(self):   # Only Dog has this
        return "Bark! Bark!"

dog = Dog("Rex")
print(dog.fetch())  # Works
print(dog.bark())   # Works
```

**Key Point:** Child can have parent's methods + its own methods

---

### 4️⃣ USING super()

Call parent's methods from child class using `super()`.

```python
class Vehicle:
    def __init__(self, brand):
        self.brand = brand
    
    def start(self):
        return f"{self.brand} vehicle started"

class Car(Vehicle):
    def __init__(self, brand, color):
        super().__init__(brand)  # Call parent's __init__
        self.color = color
    
    def start(self):
        parent_start = super().start()  # Call parent's start()
        return f"{parent_start}, painting: {self.color}"

car = Car("Toyota", "Red")
print(car.start())  # Output: Toyota vehicle started, painting: Red
```

**When to use:** 
- To call parent's `__init__` when child has additional attributes
- To add child-specific logic on top of parent's logic

---

### 5️⃣ MULTI-LEVEL INHERITANCE

Inheritance chain: Grandparent → Parent → Child

```python
class A:  # Grandparent
    def method_a(self):
        return "From A"

class B(A):  # Parent (inherits from A)
    def method_b(self):
        return "From B"

class C(B):  # Child (inherits from B, which inherits from A)
    def method_c(self):
        return "From C"

c = C()
print(c.method_a())  # From A (grandparent's method)
print(c.method_b())  # From B (parent's method)
print(c.method_c())  # From C (own method)
```

**Hierarchy:** C → B → A (traces up the chain)

---

### 6️⃣ CHECKING INHERITANCE

Use `isinstance()` and `issubclass()` to check relationships.

```python
class Student:
    pass

class Programmer(Student):
    pass

programmer = Programmer()

# Check if object is instance of class
print(isinstance(programmer, Programmer))  # True
print(isinstance(programmer, Student))     # True (child is instance of parent too!)

# Check if class is subclass
print(issubclass(Programmer, Student))     # True
print(issubclass(Student, Programmer))     # False
```

---

### 7️⃣ REAL-WORLD EXAMPLE: Bank Accounts

```python
class BankAccount:  # Parent: Generic account
    def __init__(self, holder, balance):
        self.holder = holder
        self.balance = balance
    
    def deposit(self, amount):
        self.balance += amount
        return f"Deposited ${amount}"
    
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            return f"Withdrawn ${amount}"
        return "Insufficient balance"

class SavingsAccount(BankAccount):  # Child: Savings
    def __init__(self, holder, balance, interest_rate):
        super().__init__(holder, balance)
        self.interest_rate = interest_rate
    
    def add_interest(self):
        interest = self.balance * (self.interest_rate / 100)
        self.balance += interest
        return f"Interest added: ${interest}"

class CheckingAccount(BankAccount):  # Child: Checking
    def __init__(self, holder, balance, overdraft_limit):
        super().__init__(holder, balance)
        self.overdraft_limit = overdraft_limit
    
    def withdraw(self, amount):  # Override to allow overdraft
        if amount <= self.balance + self.overdraft_limit:
            self.balance -= amount
            return f"Withdrawn ${amount}"
        return "Exceeded overdraft limit"

# Usage
savings = SavingsAccount("John", 1000, 5)
print(savings.deposit(500))      # From parent
print(savings.add_interest())    # From child

checking = CheckingAccount("Jane", 500, 100)
print(checking.withdraw(600))    # Custom withdraw from child
```

---

## Common Mistakes to Avoid ❌

| Mistake | Problem | Solution |
|---------|---------|----------|
| Forgetting `()` | `class Dog Animal:` | Use `class Dog(Animal):` |
| Not using `super()` | Parent attributes not initialized | Use `super().__init__()` |
| Circular inheritance | Class inherits from itself | Avoid cycles in hierarchy |
| Too many levels | Hard to follow inheritance chain | Keep hierarchy 2-3 levels max |

---

## When to Use Inheritance?

✅ **Use Inheritance when:**
- Classes share common properties/methods
- There's a logical parent-child relationship
- You want to reduce code duplication
- You need polymorphism

❌ **Don't use Inheritance when:**
- Classes are unrelated
- Just sharing a few methods (use composition instead)
- It makes code more complicated

---

## Benefits of Inheritance

| Benefit | Explanation |
|---------|-------------|
| **Code Reusability** | Write once, use many times |
| **DRY Principle** | Don't Repeat Yourself |
| **Better Organization** | Logical class hierarchy |
| **Easy Maintenance** | Update parent, all children benefit |
| **Polymorphism** | Same method name, different behaviors |

---

## Practice Exercises

### Exercise 1: Basic Inheritance
Create a `Person` class with `name` and `age`. Create a `Student` class that inherits from `Person` and adds `student_id` and `grade` attributes. Create objects and display information.

### Exercise 2: Method Override
Create a `Shape` class with `area()` method. Create `Circle` and `Rectangle` child classes that override `area()` with their own calculation.

### Exercise 3: Using super()
Create a `Vehicle` class with `__init__()`. Create `Car` class that inherits from `Vehicle` and adds `num_doors`. Use `super()` to initialize parent attributes.

### Exercise 4: Real-world Scenario
Create an `Employee` class (parent) with `name`, `salary`, `work()` method. Create `Manager` and `Developer` classes (children) that override `work()` differently.

---

## Summary Flowchart

```
                    ┌─────────────┐
                    │ Parent Class│
                    │  (Vehicle)  │
                    └──────┬──────┘
                           │
                    ┌──────┴──────┐
                    │   Inherits  │
                    └──────┬──────┘
                           │
        ┌──────────────────┼──────────────────┐
        │                  │                  │
   ┌────▼─────┐   ┌────────▼──────┐   ┌──────▼───┐
   │ Car      │   │  Motorcycle   │   │ Truck    │
   │(Child 1) │   │ (Child 2)     │   │(Child 3) │
   └──────────┘   └───────────────┘   └──────────┘
   (gets parent's methods + own methods)
```

---

## Quick Reference

```python
# Basic Inheritance
class Child(Parent):
    pass

# Override Method
class Child(Parent):
    def method(self):
        # New implementation
        pass

# Using super()
class Child(Parent):
    def __init__(self):
        super().__init__()  # Call parent's __init__
    
    def method(self):
        return super().method()  # Call parent's method

# Check Inheritance
isinstance(obj, Class)      # Is obj an instance of Class?
issubclass(Child, Parent)   # Is Child a subclass of Parent?
```

---

## Next Steps

Once you master inheritance, learn:
- **Composition**: Alternative to inheritance (has-a relationship)
- **Polymorphism**: Using parent class reference for child objects
- **Abstract Classes**: Classes that can't be instantiated directly
- **Multiple Inheritance**: Class inheriting from multiple parents

---

**Keep Practicing! 🚀**

Run `inheritace.py` to see all 7 concepts in action!
