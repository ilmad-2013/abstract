from abc import ABC, abstractmethod

class abstract_class(ABC):

    def print(self,x):
        print("passed value:", x)

        @abstractmethod
        def task(self):
            print("Were inside Absctract class")

class test_class(Absclass):
    def task(self):
        print("Inside the test class")

test_obj = test_class()
test_obj.task()
test_obj.print("100")