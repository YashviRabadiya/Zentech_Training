# - __take loan from bank at 7% interest rate for a time periode and pay EMIs__

class Loan:

    def __init__(self, principal, time_period):
        self.principal = principal
        self.time_period = time_period
        self.interest_rate = 7 
    def calculate_emi(self):
        P = self.principal
        r = self.interest_rate / (12 * 100)  # monthly interest rate
        n = self.time_period * 12  # total number of monthly payments

        emi = (P * r * (1 + r) ** n) / ((1 + r) ** n - 1)
        return emi

    def total_payment(self):
        emi = self.calculate_emi()
        total_payment = emi * self.time_period * 12
        return total_payment

    def total_interest(self):
        total_payment = self.total_payment()
        total_interest = total_payment - self.principal
        return total_interest
    
    def view_loan_details(self):
        emi = self.calculate_emi()
        total_payment = self.total_payment()
        total_interest = self.total_interest()
        return {
            "Principal": self.principal,
            "Time Period (years)": self.time_period,
            "Interest Rate (%)": self.interest_rate,
            "EMI": emi,
            "Total Payment": total_payment,
            "Total Interest": total_interest
        }