from abc import ABC, abstractmethod

class AbstractClass(ABC):
    
    def pri(self, x ):
        print(f"Passing Value: {x}")

    @abstractmethod
    def task(self):
        print("We are inside the Abstract Class")

class TestClass(AbstractClass):

    def task(self):
        print("We are inside Test Class")
    
testobj = TestClass()
testobj.task()
testobj.pri(100)