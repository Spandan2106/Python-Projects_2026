class ExpenseSplitter:
            print("Payer not found!")
            return

        if any(p not in self.balances for p in participants):
            print("Participant not found!")
            return

        share = amount / len(participants)

        self.balances[paid_by] += amount

        for person in participants:
            self.balances[person] -= share

        print("Expense added!")

    def show_balances(self):
        for person, balance in self.balances.items():
            print(person, ":", round(balance, 2))

    def settle(self):

        creditors = []
        debtors = []

        for person, balance in self.balances.items():
            if balance > 0.001:
                creditors.append([person, balance])
            elif balance < -0.001:
                debtors.append([person, -balance])

        print("\nSuggested Settlements:")
    print("3. Show Balances")
    print("4. Settle Expenses")
    print("5. Exit")

        splitter.show_balances()
