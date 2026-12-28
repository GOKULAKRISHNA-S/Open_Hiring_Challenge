def main() -> None :
    # Day 1 - Python Baseline Assessment
    # Q1: Swap two numbers
    a = 10
    b = 20
    
    a, b = b, a
    
    print("Q1 - Swapped:", a, b)
    
    
    # Q2: Find the largest of three numbers
    a = 10
    b = 25
    c = 15
    
    if a >= b and a >= c:
        print("Q2 - Largest:", a)
    elif b >= a and b >= c:
        print("Q2 - Largest:", b)
    else:
        print("Q2 - Largest:", c)
    
    
    # Q3: Count vowels in a string
    word = "BlackRock"
    count = 0
    
    for ch in word.lower():
        if ch in "aeiou":
            count += 1
    
    print("Q3 - Vowels:", count)
    
    
    # Q4: Find the sum of a list without sum()
    numbers = [10, 20, 30, 40, 50]
    total = 0
    
    for num in numbers:
        total += num
    
    print("Q4 - Sum:", total)
    
    
    # Q5: Check whether a number is prime
    n = 17
    is_prime = True
    
    if n <= 1:
        is_prime = False
    else:
        for i in range(2, n):
            if n % i == 0:
                is_prime = False
                break
    
    if is_prime:
        print("Q5 - Prime Number")
    else:
        print("Q5 - Not Prime")
    

if __name__ == "__main__":
    main()
