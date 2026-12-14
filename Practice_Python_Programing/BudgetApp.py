class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []

    def __str__(self):
        title = f"{self.name:*^30}\n"
        items = ''
        for item in self.ledger:
            amount = f"{item['amount']:.2f}"
            description = item['description'][:23]
            items += f"{description:<23}{amount:>7}\n"
            total = f"Total: {self.get_balance():.2f}\n"
        return title + items + total

    def deposit(self, amount, description=''):
        self.ledger.append({'amount': amount, 'description': description})

    def withdraw(self, amount, description=''):
        if self.check_funds(amount):
            self.ledger.append({'amount': -amount, 'description': description})
            return True
        return False

    def get_balance(self):
        return sum(item['amount'] for item in self.ledger)

    def transfer(self, amount, category):
        if self.check_funds(amount):
            self.withdraw(amount, f'Transfer to {category.name}')
            category.deposit(amount, f'Transfer from {self.name}')
            return True
        return False
    
    def check_funds(self, amount):
        if self.get_balance() >= amount:
            return True
        return False

def create_spend_chart(categories):
    total_spent = sum(-item['amount'] for category in categories for item in category.ledger if item['amount'] < 0)
    spent_percentages = [(category.name, -sum(item['amount'] for item in category.ledger if item['amount'] < 0) / total_spent *100) for category in categories]
    chart = "Percentage spent by category\n"
    for i in range(100, -1, -10):
        chart += f"{i:>3}|"
        for name, percentage in spent_percentages:
            chart += " o " if percentage >= i else "  "
            chart += "\n"
            chart += "    " + "-" * (len(categories) * 3 + 1) + "\n"
    max_length = max(len(name) for name, _ in spent_percentages)
    for i in range(max_length):
        chart += "     "
        for name, _ in spent_percentages:
            chart += f" {name[i] if i < len(name) else ' '} "
        chart += " \n"
    return chart

food = Category('Food')
food.deposit(1000, 'initial deposit')
food.withdraw(10.15, 'groceries')
food.withdraw(15.89, 'restaurant and more food for dessert')
clothing = Category('Clothing')
food.transfer(50, clothing)
print(food)