"""
Solutions: OOP Patterns & Classes
"""

# NOTE: These are reference implementations. Study and understand them!

def create_person_class(*args):
    """Create a Person class with name and age"""
    class Person:
        def __init__(self, name, age):
            self.name = name
            self.age = age
        
        def introduce(self):
            return f"Hi, I'm {self.name} and I'm {self.age} years old"
    
    return Person

def create_counter_class(*args):
    """Create a Counter class"""
    class Counter:
        def __init__(self):
            self.count = 0
        
        def increment(self):
            self.count += 1
        
        def get_count(self):
            return self.count
    
    return Counter

def create_rectangle_class(*args):
    """Create Rectangle class with area and perimeter methods"""
    class Rectangle:
        def __init__(self, width, height):
            self.width = width
            self.height = height
        
        def area(self):
            return self.width * self.height
        
        def perimeter(self):
            return 2 * (self.width + self.height)
    
    return Rectangle

def create_bank_account(*args):
    """Create BankAccount with deposit/withdraw"""
    class BankAccount:
        def __init__(self, balance=0):
            self.balance = balance
        
        def deposit(self, amount):
            self.balance += amount
        
        def withdraw(self, amount):
            if amount <= self.balance:
                self.balance -= amount
                return True
            return False
        
        def get_balance(self):
            return self.balance
    
    return BankAccount

def create_student_class(*args):
    """Create Student class with grades"""
    class Student:
        def __init__(self, name):
            self.name = name
            self.grades = []
        
        def add_grade(self, grade):
            self.grades.append(grade)
        
        def average(self):
            if not self.grades:
                return 0
            return sum(self.grades) / len(self.grades)
    
    return Student

def create_stack_class(*args):
    """Create Stack data structure"""
    class Stack:
        def __init__(self):
            self.items = []
        
        def push(self, item):
            self.items.append(item)
        
        def pop(self):
            if self.items:
                return self.items.pop()
            return None
        
        def peek(self):
            if self.items:
                return self.items[-1]
            return None
        
        def is_empty(self):
            return len(self.items) == 0
    
    return Stack

def create_queue_class(*args):
    """Create Queue data structure"""
    class Queue:
        def __init__(self):
            self.items = []
        
        def enqueue(self, item):
            self.items.append(item)
        
        def dequeue(self):
            if self.items:
                return self.items.pop(0)
            return None
        
        def is_empty(self):
            return len(self.items) == 0
    
    return Queue

def create_inheritance_example(*args):
    """Create Animal and Dog classes (inheritance)"""
    class Animal:
        def __init__(self, name):
            self.name = name
        
        def speak(self):
            return "Some sound"
    
    class Dog(Animal):
        def speak(self):
            return "Woof!"
    
    return Animal, Dog

def create_property_example(*args):
    """Create class with @property decorator"""
    class Circle:
        def __init__(self, radius):
            self._radius = radius
        
        @property
        def radius(self):
            return self._radius
        
        @radius.setter
        def radius(self, value):
            if value > 0:
                self._radius = value
        
        @property
        def area(self):
            return 3.14159 * self._radius ** 2
    
    return Circle

def create_static_method_example(*args):
    """Create class with static method"""
    class MathUtils:
        @staticmethod
        def add(a, b):
            return a + b
        
        @staticmethod
        def multiply(a, b):
            return a * b
    
    return MathUtils

def create_class_method_example(*args):
    """Create class with class method"""
    class Person:
        count = 0
        
        def __init__(self, name):
            self.name = name
            Person.count += 1
        
        @classmethod
        def get_count(cls):
            return cls.count
    
    return Person

def create_magic_methods_example(*args):
    """Create class with __str__ and __repr__"""
    class Book:
        def __init__(self, title, author):
            self.title = title
            self.author = author
        
        def __str__(self):
            return f"{self.title} by {self.author}"
        
        def __repr__(self):
            return f"Book('{self.title}', '{self.author}')"
    
    return Book

def create_context_manager(*args):
    """Create context manager class"""
    class FileManager:
        def __init__(self, filename):
            self.filename = filename
            self.file = None
        
        def __enter__(self):
            self.file = open(self.filename, 'w')
            return self.file
        
        def __exit__(self, exc_type, exc_val, exc_tb):
            if self.file:
                self.file.close()
    
    return FileManager

def create_iterator_class(*args):
    """Create custom iterator"""
    class Counter:
        def __init__(self, max_num):
            self.max_num = max_num
            self.current = 0
        
        def __iter__(self):
            return self
        
        def __next__(self):
            if self.current < self.max_num:
                self.current += 1
                return self.current
            raise StopIteration
    
    return Counter

def create_singleton_pattern(*args):
    """Create Singleton pattern"""
    class Singleton:
        _instance = None
        
        def __new__(cls):
            if cls._instance is None:
                cls._instance = super().__new__(cls)
            return cls._instance
    
    return Singleton
