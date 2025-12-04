
from django import forms

class LoanForm(forms.Form):
    Age = forms.IntegerField()
    Monthly_Income = forms.IntegerField()
    Credit_Score = forms.IntegerField()
    Loan_Tenure_Years = forms.IntegerField()
    Existing_Loan_Amount = forms.IntegerField()
    Num_of_Dependents = forms.IntegerField()