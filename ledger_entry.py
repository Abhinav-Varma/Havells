class LedgerEntry:
    def __init__(self, payment_id, account_id, amount, type_):
        self.payment_id = payment_id
        self.account_id = account_id
        self.amount = amount
        self.type = type_
        self.status = 'PENDING'