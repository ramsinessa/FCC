class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []

    def deposit(self, amount, description = ""):
        self.ledger.append({'amount': amount, 'description': description})

    def withdraw(self, amount, description = ""): 
        if self.check_funds(amount):
            self.ledger.append({'amount': -(amount), 'description': description})
            return True
        else:
            return False


    def get_balance(self):
        total = 0
        for item in self.ledger:
            total += item['amount']
        return total

    def transfer(self, amount, other):
        if self.withdraw(amount, f"Transfer to {other.name}"):
            other.deposit(amount, f"Transfer from {self.name}")
            return True
        else:
            return False

    def check_funds(self, amount):
        if amount > self.get_balance():
            return False
        else:
            return True

    def __str__(self):
        output = ""
        output += (f"{self.name}".center(30, "*") + "\n")
        for i in self.ledger:

            desc = i['description'][:23]
            desc = desc.ljust(23)
            amt = f"{i['amount']:>7.2f}"
            output += desc + amt + "\n"
        output += f"Total: {self.get_balance():.2f}"
        
       
        return output

def create_spend_chart(categories):
    output = ""
    output += "Percentage spent by category"
    output += "\n"
    

    total = 0
    spent_per_category = []
    for category in categories:
        category_total = 0
        for item in category.ledger:
            if item['amount'] < 0:
                total += -item['amount']
                category_total += -item['amount']
        spent_per_category.append(category_total)
    percentages = []
    for category_spent in spent_per_category:
        value = (category_spent / total) * 100
        f_value = int(value/10) * 10
        percentages.append(f_value)

    for i in range(100, -1, -10):
        output += f"{i:>3}| "
        for p in percentages:
            if p >= i:
                output += "o  "
            else:
                output += "   "
        output += "\n"

    output += "    " + "-" * (len(categories) * 3 + 1)
    output += "\n"
    
    names = [category.name for category in categories]
    max_len = max(len(name) for name in names)
    for i in range(max_len):
        output += "     "
        for name in names:
            if i < len(name):
                output += name[i] + "  "
            else:
                output += "   "
        if i < max_len - 1:
            output += "\n"

    return output


