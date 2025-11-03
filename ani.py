from abc import ABC, abstractmethod

class Animal(ABC):

    def move(self):
        pass

class Human(Animal):

    def move(self):
        print("I can walk and run")

class Dog(Animal):
    
    def move(self):
        print("I can walk")

class Snake(Animal):
    
    def move(self):
        print("I can slither through the woods")

class Lion(Animal):
    
    def move(self):
        print("I can roar and crawl up to you")

H = Human()
H.move()

D = Dog()
D.move()

S = Snake()
S.move()

L = Lion()
L.move()