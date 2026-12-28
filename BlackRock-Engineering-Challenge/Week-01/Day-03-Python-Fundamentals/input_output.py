
def main() -> None:
    
    # Day 3 - Input and Output
    # Getting user input
    name = input("Enter your name: ")
    age = int(input("Enter your age: "))    
    print("\n--- User Details ---")
    print("Name:", name)
    print("Age:", age)

    # Taking two numbers
    a = float(input("\nEnter first amount: "))
    b = float(input("Enter second amount: "))
    total = a + b
    print("Total Amount:", total)    
    # Formatted output using f-strings
    print(f"{name}, your total transaction amount is Rs. {total:.2f}")


if __name__ == "__main__":
    main()
