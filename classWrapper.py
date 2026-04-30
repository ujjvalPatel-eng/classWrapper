
class employee:
    def __init__(self, name, age, salary):
        self._name = name
        self._age = age
        self._salary = salary

    def display(self):
        print(f"Name: {self._name}, Age: {self._age}, Salary: {self._salary}")


class manager(employee):
    def __init__(self, name, age, department):
        super().__init__(name, age, 0)  # Initialize salary to 0 for managers
        self._department = department

    def display(self):
        super().display()
        print(f"Department: {self._department}")

class developer(employee):
    def __init__(self, name, age, programming_language):
        super().__init__(name, age, 0)  # Initialize salary to 0 for developers
        self._programming_language = programming_language

    def display(self):
        super().display()
        print(f"Programming Language: {self._programming_language}")

emp = None      
mgr = None
dev = None

while True:
    print("make a choice:")
    print("1. Create Employee")
    print("2. Create Manager")
    print("3. create Developer")
    print("4. Display Information")
    print("5. Exit")

    choice = input("Enter your choice: ")
    

    match choice:

        case "1":
            
            name = input("Enter employee name: ")
            age = int(input("Enter employee age: "))
            salary = float(input("Enter employee salary: "))
            emp = employee(name, age,salary)
            print("\n--------- Choose Another Option ---------\n")
        case "2":
            
            name = input("Enter manager name: ")
            age = int(input("Enter manager age: "))
            department = input("Enter manager department: ")
            mgr = manager(name, age, department)
            print("\n--------- Choose Another Option ---------\n")
        case "3":
            name = input("Enter developer name: ")
            age = int(input("Enter developer age: "))
            programming_language = input("Enter programming language: ")
            dev = developer(name, age, programming_language)
            print("\n--------- Choose Another Option ---------\n")
        case "4":
            print("\n--------- Employee Information ---------")
            
            choice2 = input("Choose type to display (1. Employee, 2. Manager, 3. Developer): ")
            match choice2:
                case "1":
                    if emp is not None and isinstance(emp, employee):
                        emp.display()
                    else:
                        print("---------\n")
                        print("No employee created yet.")
                        print("\n---------")
                case "2":
                    if mgr is not None and isinstance(mgr, manager):
                        mgr.display()
                    else:
                        print("---------\n")
                        print("No manager created yet.")
                        print("\n---------")
                case "3":
                    if dev is not None and isinstance(dev, developer):
                        dev.display()
                    else:
                        print("---------\n")
                        print("No developer created yet.")
                        print("\n---------")
                
            print("\n--------- Choose Another Option ---------\n")
        case "5":
            print("Exiting...")
            break
        case _:
            print("Invalid choice. Please try again.")