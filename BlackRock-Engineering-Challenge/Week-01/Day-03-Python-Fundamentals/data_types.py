def main() -> None:
    
    # Day 3 - Data Types
    
    number = 100
    price = 250.50
    company = "BlackRock"
    active = True
    
    # Check data types
    print(type(number))
    print(type(price))
    print(type(company))
    print(type(active))
    
    # Type conversion
    x = "100"
    y = int(x)
    
    print("Original:", x, type(x))
    print("Converted:", y, type(y))
    
    # More conversions
    a = float(25)
    b = str(500)
    c = bool(1)
    
    print(a, type(a))
    print(b, type(b))
    print(c, type(c))


if __name__ == "__main__":
    main()
