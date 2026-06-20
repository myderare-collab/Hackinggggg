class Category():
    def __init__(self, name):
        self.name = name
        self.ledger = []

    def deposit(self, amount, description=""):
        self.ledger.append({
            "amount" : amount,
            "description" : description
            })
            
    def withdraw(self, amount, description =""):
        if self.get_balance() >= amount:
            self.ledger.append({
                "amount" : -amount,
                "description" : description
            })
            return True
        return False

    def get_balance(self):
        total = 0
        for item in self.ledger:
            total += item["amount"]
        return total

    def transfer(self, amount, category):
        if self.withdraw(amount, "Transfer to " + category.name):
            category.deposit(amount, "Transfer from " + self.name)
            return True
        return False
            

    def check_funds(self, amount):
        if self.get_balance() < amount:
            return False
        return True

    def __str__(self):
        output = f"{self.name:*^30}\n" 
        for item in self.ledger:
            description = item["description"]
            amount = item["amount"]
            description = description[:23]
            amount = f"{amount:.2f}"
            line = f"{description:<23}{amount:>7}"
            output += line + "\n"
        output += "Total: " + str(self.get_balance())
        return output
        


def create_spend_chart(categories):
    title = "Percentage spent by category\n"
    spent = []
    percentages = []

    for category in categories:
        total_spent = 0
        for item in category.ledger:
            if item["amount"] < 0:
                total_spent += -item["amount"]
        spent.append(total_spent)

    total_per_categories = sum(spent)

    for num in spent:
        percentage = int((num / total_per_categories) * 100)
        percentage = (percentage // 10) * 10
        percentages.append(percentage)

    for i in range(100, -1, -10):
        title += f"{i:>3}| "
        for p in percentages:
            if p >= i:
                title += "o  "
            else:
                title += "   "
        title += "\n"

    title += "    " + "-" * (len(categories) * 3 + 1) + "\n"

    max_len = max(len(category.name) for category in categories)
    lines = []

    for i in range(max_len):
        line = "     "
        for category in categories:
            if i < len(category.name):
                line += category.name[i] + "  "
            else:
                line += "   "
        lines.append(line)

    title += "\n".join(lines)
    return title