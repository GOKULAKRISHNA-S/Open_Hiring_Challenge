def main() -> None:
    # Day 1 - Data Literacy Assessment

    # Sample financial transaction dataset
    transactions = [1200, 2500, 1800, 3000, 1500,
                    2200, 4000, 1700, 2800, 1300]
    
    # Q1: Calculate total transactions
    total = sum(transactions)
    print("Q1 - Total:", total)
    
    # Q2: Calculate average transaction
    average = total / len(transactions)
    print("Q2 - Average:", average)
    
    # Q3: Find highest transaction
    highest = max(transactions)
    print("Q3 - Highest:", highest)
    
    # Q4: Find lowest transaction
    lowest = min(transactions)
    print("Q4 - Lowest:", lowest)
    
    # Q5: Count transactions above 2000
    count = 0    
    for amount in transactions:
        if amount > 2000:
            count += 1
    print("Q5 - Above 2000:", count)
    

if __name__ == "__main__":
    main()