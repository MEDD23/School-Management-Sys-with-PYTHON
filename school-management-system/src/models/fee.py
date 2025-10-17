class Fee:
    def __init__(self, student_id, amount_due, amount_paid=0):
        self.student_id = student_id
        self.amount_due = amount_due
        self.amount_paid = amount_paid
        self.due_date = None

    def set_due_date(self, due_date):
        self.due_date = due_date

    def update_payment(self, amount):
        self.amount_paid += amount

    def get_balance(self):
        return self.amount_due - self.amount_paid

    def is_paid(self):
        return self.get_balance() <= 0

    def __str__(self):
        return f"Fee(student_id={self.student_id}, amount_due={self.amount_due}, amount_paid={self.amount_paid}, balance={self.get_balance()})"