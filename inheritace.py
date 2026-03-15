"""
INHERITANCE IN PYTHON - BEGINNER TUTORIAL
==========================================
Inheritance allows a class to inherit properties and methods from another class.
"""

print("=" * 70)
print("EXAMPLE 1: BASIC INHERITANCE")
print("=" * 70)

# PARENT CLASS
class Animal:
    def __init__(self, name):
        self.name = name
    
    def speak(self):
        return f"{self.name} makes a sound"

# CHILD CLASS (inherits from Animal)
class Dog(Animal):
    pass

# Create a Dog object
dog = Dog("Buddy")
print(dog.speak())  # Output: Buddy makes a sound
print(f"Dog's name: {dog.name}\n")  # Accessing parent's attribute


print("=" * 70)
print("EXAMPLE 2: METHOD OVERRIDE (Polymorphism)")
print("=" * 70)

class Animal2:
    def __init__(self, name):
        self.name = name
    
    def speak(self):
        return f"{self.name} makes a sound"

class Dog2(Animal2):
    def speak(self):  # Override parent's method
        return f"{self.name} says: Woof! Woof!"

class Cat(Animal2):
    def speak(self):  # Each child has its own speak
        return f"{self.name} says: Meow!"

class Cow(Animal2):
    def speak(self):
        return f"{self.name} says: Moo!"

# Test all animals
dog2 = Dog2("Rex")
cat = Cat("Whiskers")
cow = Cow("Daisy")

print(dog2.speak())
print(cat.speak())
print(cow.speak())
print()


print("=" * 70)
print("EXAMPLE 3: ADDING NEW METHODS TO CHILD CLASS")
print("=" * 70)

class Animal3:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def display_info(self):
        return f"Name: {self.name}, Age: {self.age}"

class Dog3(Animal3):
    def fetch(self):  # New method only for Dog
        return f"{self.name} is fetching the ball!"
    
    def play(self):  # Another new method
        return f"{self.name} is playing happily!"

dog3 = Dog3("Max", 3)
print(dog3.display_info())  # From parent
print(dog3.fetch())  # From child
print(dog3.play())  # From child
print()


print("=" * 70)
print("EXAMPLE 4: USING super() TO CALL PARENT'S METHOD")
print("=" * 70)

class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    
    def display(self):
        return f"Brand: {self.brand}, Model: {self.model}"

class Car(Vehicle):
    def __init__(self, brand, model, color):
        super().__init__(brand, model)  # Call parent's __init__
        self.color = color
    
    def display(self):
        parent_display = super().display()  # Call parent's display
        return f"{parent_display}, Color: {self.color}"

car = Car("Toyota", "Camry", "Blue")
print(car.display())
print()


print("=" * 70)
print("EXAMPLE 5: MULTI-LEVEL INHERITANCE (Inheritance Chain)")
print("=" * 70)

class Vehicle2:
    def __init__(self, name):
        self.name = name
    
    def move(self):
        return f"{self.name} is moving..."

class Car2(Vehicle2):  # Car inherits from Vehicle
    def honk(self):
        return f"{self.name} is honking: Beep! Beep!"

class ElectricCar(Car2):  # ElectricCar inherits from Car (which inherits from Vehicle)
    def charge(self):
        return f"{self.name} is charging..."

# Create ElectricCar object
tesla = ElectricCar("Tesla Model 3")
print(tesla.move())    # From Vehicle2
print(tesla.honk())    # From Car2
print(tesla.charge())  # From ElectricCar
print()


print("=" * 70)
print("EXAMPLE 6: PRACTICAL REAL-WORLD EXAMPLE")
print("=" * 70)

class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.balance = balance
    
    def deposit(self, amount):
        self.balance += amount
        return f"Deposited ${amount}. New balance: ${self.balance}"
    
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            return f"Withdrawn ${amount}. New balance: ${self.balance}"
        return "Insufficient balance!"
    
    def show_balance(self):
        return f"Balance: ${self.balance}"

class SavingsAccount(BankAccount):
    def __init__(self, account_holder, balance, interest_rate):
        super().__init__(account_holder, balance)
        self.interest_rate = interest_rate
    
    def add_interest(self):
        interest = self.balance * (self.interest_rate / 100)
        self.balance += interest
        return f"Interest added: ${interest:.2f}. New balance: ${self.balance:.2f}"

class CheckingAccount(BankAccount):
    def __init__(self, account_holder, balance, overdraft_limit):
        super().__init__(account_holder, balance)
        self.overdraft_limit = overdraft_limit
    
    def withdraw(self, amount):
        if amount <= self.balance + self.overdraft_limit:
            self.balance -= amount
            return f"Withdrawn ${amount}. New balance: ${self.balance}"
        return "Exceeded overdraft limit!"

# Create accounts
savings = SavingsAccount("Rahul", 1000, 5)  # 5% interest
checking = CheckingAccount("Priya", 500, 100)  # $100 overdraft limit

print("=== SAVINGS ACCOUNT ===")
print(savings.deposit(500))
print(savings.add_interest())
print(savings.show_balance())

print("\n=== CHECKING ACCOUNT ===")
print(checking.withdraw(600))  # Can withdraw more than balance (overdraft)
print(checking.show_balance())
print()


print("=" * 70)
print("EXAMPLE 7: CHECK INHERITANCE (isinstance & issubclass)")
print("=" * 70)

# Using isinstance() - checks if object is instance of a class
print(f"Is dog a Dog? {isinstance(dog, Dog)}")
print(f"Is dog an Animal? {isinstance(dog, Animal)}")

# Using issubclass() - checks if class is subclass of another
print(f"Is Dog a subclass of Animal? {issubclass(Dog, Animal)}")
print(f"Is Car a subclass of Vehicle2? {issubclass(Car2, Vehicle2)}")
print()


print("=" * 70)
print("KEY TAKEAWAYS:")
print("=" * 70)
print("""
1. INHERITANCE: Child class inherits parent's properties and methods
2. REUSABILITY: Write code once, use in multiple child classes
3. METHOD OVERRIDE: Child can change parent's method behavior
4. super(): Access parent's methods in child class
5. Multi-level: Can have chain of inheritance (A→B→C)
6. isinstance(): Check if object is instance of class
7. issubclass(): Check if class inherits from another

BENEFITS:
✓ Code reusability
✓ Better organization
✓ Easier maintenance
✓ Polymorphism (same method, different behaviors)
""")
