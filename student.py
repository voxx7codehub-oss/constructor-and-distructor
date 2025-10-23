class Faculty:
    def __init__(self, name):
        self.name = name
        print("Constructor called for Faculty:",self.name)

    def display_name(self):  
        print("Faculty name is:", self.name)

Faculty = Faculty(" hey,there im  balu ")
Faculty.display_name()


    
