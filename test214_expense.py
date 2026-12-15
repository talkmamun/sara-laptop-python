print("Hi! Welcome!")


expenses = []


# FR-03
# [{"item": "XYZ", "amount": 123, "category": "abc"}]
def get_category_wise_data(data):
    res = {}  # {"abc": 123}
    for expense in data:
        category = expense["category"]
        amount = expense["amount"]
        res[category] = res.get(category, 0) + amount
    return res


# FR-04
# [{"item": "XYZ", "amount": 123, "category": "abc"}]
def get_total_amount(data):
    total = 0
    for expense in data:
        total = total + expense["amount"]
    return total


# FR-05
# {"abc": 123, "xyz": 567}
def get_max_cost(data):
    top_name = ""
    top_amount = 0

    for category, amount in data.items():
        if amount > top_amount:
            top_name = category
            top_amount = amount

    return top_name, top_amount


while True:
    # FR-01
    item = input("Item (or 'done' to finish): ")

    if item == "done":
        break

    amount = int(input("Amount: "))
    category = input("Category: ")

    # FR-02
    if category == "":
        category = "other"

    print(item, amount, category)
    # FR-01
    expenses.append(
        {
            "item": item,
            "amount": amount,
            "category": category,
        }
    )

# FR-07
if len(expenses) == 0:
    print("No expenses entered.")
else:
    print(expenses)
    category_wise_data = get_category_wise_data(expenses)
    print(category_wise_data)
    total_amount = get_total_amount(expenses)
    print("Total Amount:", total_amount)
    res = get_max_cost(category_wise_data)
    print(f"Top Category: {res[0]} - Amount: {res[1]}")

    # FR-06
    for category, amount in category_wise_data.items():
        print(f"Category: {category}")
        print(f"Amount: {amount}")
        print(f"Share: {(amount/total_amount)*100}%")

print("Done! Thanks for using this app!")