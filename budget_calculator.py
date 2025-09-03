def expense_analyzer():
    print("=== Monthly Expense Analyzer ===")

    # Income input
    income = float(input("Enter your monthly income ($): "))

    # Expense categories
    categories = ["Housing", "Food", "Transport", "Entertainment", "Other"]
    expenses = {}

    total_expenses = 0
    for category in categories:
        amount = float(input(f"{category} expenses ($): "))
        expenses[category] = amount
        total_expenses += amount

    # Summary
    savings = income - total_expenses

    print("\n--- Expense Breakdown ---")
    for category, amount in expenses.items():
        percent = (amount / income) * 100 if income > 0 else 0
        print(f"{category}: ${amount:.2f} ({percent:.1f}%)")

    print("\n--- Summary ---")
    print(f"Total Expenses: ${total_expenses:.2f}")
    print(f"Remaining Savings: ${savings:.2f}")

    # Basic check: common budget rule (50/30/20)
    print("\n--- Budget Health Check (50/30/20 Rule) ---")
    housing_limit = income * 0.5
    needs_limit = income * 0.5
    wants_limit = income * 0.3
    savings_target = income * 0.2

    if expenses["Housing"] > housing_limit:
        print("⚠️ Housing is above recommended 50% of income.")
    if savings < savings_target:
        print("⚠️ Savings below 20% of income target.")
    else:
        print("✅ Spending and savings look balanced.")

# Run
expense_analyzer()
