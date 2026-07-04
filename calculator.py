HISTORY_FILE = "calc_history.txt"

class Calculator:

    def __init__(self):
        self.history = self.load_history()      #Load of previous calc history
    
    def load_history(self):     #Read the Caculation history and keep it ready in self.history 
        data = []
        try:
            with open(HISTORY_FILE, "r") as f:
                for line in f:
                    line = line.strip()     #Removes leading,training spaces
                    if line:        #If file is empty it will do nothing
                        data.append(line)    #Updated in the data = [] in this empty list
        except FileNotFoundError:       #If the first time opened 
            pass
        return data     #Empty list will be returned  
    
    def save_history(self):     #If new calc comes it adds to self.history variable
        with open(HISTORY_FILE, "w") as f:
            for item in self.history:
                f.write(item + "\n")     #Instead of appending we adding all lines together like ["5 * 1 = 5", "1 + 12 = 13"]
    
    def get_number(self, message):      #Keep asking the user until they provide right numbers
        while True:
            value = input(message)
            try:
                return float(value)
            except ValueError:
                print("Enter a Valid Number")

    def add(self, a, b):
        return a + b
    
    def sub(self, a, b):
        return a - b
    
    def mul(self, a, b):
        return a * b
    
    def div(self, a, b):
        try:
            return a / b
        except ZeroDivisionError:
            print("Can't be Divide by Zero")
            return None
        
    def calculate(self, choice):
        a = self.get_number(message = "Enter First number: ")
        b = self.get_number(message = "Enter Second number: ")

        if choice == "1":
            result = self.add(a, b)
            op = "+"
        elif choice == "2":
            result = self.sub(a, b)
            op = "-"
        elif choice == "3":
            result = self.mul(a, b)
            op = "*"
        elif choice == "4":
            result = self.div(a, b)
            op = "/"
        else:
            return
        
        if result is not None:
            record = f"{a} {op} {b} = {result}"     #To show the user the performed operation
            print("Result:", result)
            self.history.append(record)         #The new operation stored in self.history


    def show_history(self):      
        if not self.history:        #When self history is empty @First Time
            print("No Calculations yet")
            return None   #If this is true then the bottom ones won't be executed
        
        print("\nPrevious Calculations: ")
        for item in self.history:
            print(item)

def main():
    calc = Calculator()

    while True:
        print("\nSimple Calculator")
        print("1. ADD")
        print("2. SUBTRACT")
        print("3. MULTIPLY")
        print("4. DIVIDE")
        print("5. SHOW HISTORY")
        print("6. EXIT")

        choice = input("Choose an Option: ")

        if choice in ["1", "2", "3", "4"]:
            calc.calculate(choice)
        elif choice == "5":
            calc.show_history()
        elif choice == "6":
            calc.save_history()
            print("History Saved")
            break
        else:
            print("Invalid Operation. Try Again")



# Execute only when the user enters the input, don't run if it gets imported
if __name__ == "__main__":
    main()