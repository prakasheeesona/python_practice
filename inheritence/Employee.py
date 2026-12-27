class Employee:
    def __init__(self,name):
        self.name=name
    def login(self):
        print(f"{self.name} employee logged in")

    def work(self):
        print(f"{self.name} is working")
class DataEngineer(Employee):

    def __init__(self,name,tool):
            super().__init__(name)
            self.tool=tool

    def work(self):
            print(f"{self.name} is building pipeline using {self.tool}")

    def build_pipeline(self):
         print(f"{self.name} pipeline created using {self.tool}")

d0=Employee("prakash1")
d1=DataEngineer("prakash","Apache Spark")

d0.work()
d1.work()
d1.build_pipeline()