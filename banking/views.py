from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import BankAccount
from pathlib import Path
from django.conf import settings

import pickle
import numpy as np
from django.shortcuts import render
from .forms import LoanForm
import pandas as pd

import matplotlib
matplotlib.use("Agg")  # Required for Django (no GUI)
import matplotlib.pyplot as plt
from io import BytesIO
import base64
import pandas as pd


from finance_tools import (
    calculate_emi,
    calculate_sip,
    calculate_fd,
    calculate_rd,
    estimate_retirement_corpus,
    estimate_home_loan_eligibility,
    calculate_credit_card_balance,
    calculate_taxable_income,
    plan_budget,
    calculate_net_worth,
)
 

@login_required
def dashboard(request):
    account, _ = BankAccount.objects.get_or_create(user=request.user)
    return render(request, "dashboard.html", {"account": account})


@login_required
def deposit(request):
    account, _ = BankAccount.objects.get_or_create(user=request.user)

    if request.method == "POST":
        amount = float(request.POST.get("amount", 0))
        account.deposit(amount)
        return redirect("dashboard")

    return render(request, "deposit.html")


@login_required
def withdraw(request):
    account, _ = BankAccount.objects.get_or_create(user=request.user)

    error = None
    if request.method == "POST":
        amount = float(request.POST.get("amount", 0))
        try:
            account.withdraw(amount)
            return redirect("dashboard")
        except ValueError as e:
            error = str(e)

    return render(request, "withdraw.html", {"error": error})
# filepath: c:\Python Training\Training_Exercise\FinalProjectSubmision\online_banking\banking\views.py
@login_required
def tools_menu(request):    
    return render(request, "tools_menu.html")

@login_required
def emi_tool(request):
    result = None
    errors = None
    if request.method == 'POST':
        p = float(request.POST.get('principal', 0))
        r = float(request.POST.get('annual_rate', 0))
        n = int(request.POST.get('tenure_months', 0))
        result = calculate_emi(p, r, n)
    return render(request, 'emi.html', {'result': result})

    #return render(request, "emi.html", {"result": result, "errors": errors})

 
# -----------------------------
# 2) Systematic Investment Plan (SIP) future value
# -----------------------------
@login_required
def sip_tool(request):
    result = None
    if request.method == 'POST':
        p = float(request.POST.get('monthly_investment', 0))
        r = float(request.POST.get('annual_rate', 0))
        n = int(request.POST.get('tenure_months', 0))
        begin = bool(request.POST.get('payment_at_begin', False))
        result = calculate_sip(p, r, n, payment_at_begin=begin)
    return render(request, 'sip.html', {'result': result})


@login_required
def fd_tool(request):
    result = None
    if request.method == 'POST':
        p = float(request.POST.get('principal', 0))
        r = float(request.POST.get('annual_rate', 0))
        t = float(request.POST.get('tenure_years', 0))
        m = int(request.POST.get('compounding_frequency', 4))
        result = calculate_fd(p, r, t, m)
    return render(request, 'fd.html', {'result': result})



@login_required
def rd_tool(request):
    result = None
    if request.method == 'POST':
        d = float(request.POST.get('monthly_deposit', 0))
        r = float(request.POST.get('annual_rate', 0))
        n = int(request.POST.get('tenure', 0))
        begin = bool(request.POST.get('payment_at_begin', False))
        result = calculate_rd(d, r, n, payment_at_begin=begin)
    return render(request, 'rd.html', {'result': result})

@login_required
def retirement_tool(request):
    result = None
    if request.method == 'POST':
        def safe_float(key, default=0.0):
            v = request.POST.get(key)
            try:
                return float(v) if v not in (None, '') else default
            except Exception:
                return default
 
        ca = safe_float('current_age')
        ra = safe_float('retirement_age')
        exp = safe_float('monthly_expense_today')
        infl = safe_float('inflation_rate')
        ret = safe_float('post_retirement_return')
        le = safe_float('life_expectancy_age')
        result = estimate_retirement_corpus(ca, ra, exp, infl, ret, le)
    return render(request, 'retirement.html', {'result': result})
 
@login_required
def home_loan_tool(request):
    result = None
    if request.method == 'POST':
        inc = float(request.POST.get('monthly_income'))
        ex = float(request.POST.get('existing_emi', 0))
        r = float(request.POST.get('interest_rate'))
        t = float(request.POST.get('tenure_years'))
        foir = float(request.POST.get('foir', 0.4))
        result = estimate_home_loan_eligibility(inc, ex, r, t, foir)
    return render(request, 'home_loan.html', {'result': result})

@login_required
def cc_tool(request):
    result = None
    if request.method == 'POST':
        bal = float(request.POST.get('balance'))
        r = float(request.POST.get('annual_rate'))
        pay = float(request.POST.get('monthly_payment'))
        months = request.POST.get('months')
        months = int(months) if months else None
        result = calculate_credit_card_balance(bal, r, pay, months)
    return render(request, 'credit_card.html', {'result': result})

@login_required
def tax_tool(request):
    result = None
    if request.method == 'POST':
        gross = float(request.POST.get('gross_income', 0))
        # simple: read deductions as key:value lines
        def parse_map(text: str):
            if not text:
                return None
            d = {}
            for line in text.splitlines():
                if ':' in line:
                    k, v = line.split(':', 1)
                    d[k.strip()] = float(v.strip())
            return d
 
        ded = parse_map(request.POST.get('deductions', ''))
        exm = parse_map(request.POST.get('exemptions', ''))
        result = calculate_taxable_income(gross, ded, exm)

    return render(request, 'taxable_income.html', {'result': result})

@login_required
def budget_tool(request):
    result = None
    if request.method == 'POST':
        def safe_float(key, default=0.0):
            v = request.POST.get(key)
            try:
                return float(v) if v not in (None, '') else default
            except Exception:
                return default
 
        income = safe_float('income', 0)
        # parse expenses lines
        def parse_map(text: str):
            if not text:
                return {}
            d = {}
            for line in text.splitlines():
                if ':' in line:
                    k, v = line.split(':', 1)
                    d[k.strip()] = float(v.strip())
            return d
 
        expenses = parse_map(request.POST.get('expenses', ''))
        goal = request.POST.get('savings_goal')
        goal = float(goal) if goal else None
        result = plan_budget(income, expenses, goal)
    return render(request, 'budget.html', {'result': result})

def networth_tool(request):
    result = None
    if request.method == 'POST':
        def parse_map(text: str):
            if not text:
                return {}
            d = {}
            for line in text.splitlines():
                if ':' in line:
                    k, v = line.split(':', 1)
                    d[k.strip()] = float(v.strip())
            return d 
        assets = parse_map(request.POST.get('assets', ''))
        liabilities = parse_map(request.POST.get('liabilities', ''))
        result = calculate_net_worth(assets, liabilities)
    return render(request, 'net_worth.html', {'result': result})

#Added for Loan Prediction ML model
# load model once at import time
MODEL_PATH = settings.BASE_DIR / "ML" / "loan_model.pkl"
try:
    with open(MODEL_PATH, "rb") as f:
        LOAN_MODEL = pickle.load(f)
except Exception as e:
    LOAN_MODEL = None  # handle in view
    # optionally log the exception

def _safe_float(v, default=0.0):
    try:
        return float(v) if v not in (None, "") else default
    except Exception:
        return default

def predict_loan(request):
    result = None
    error = None
    if request.method == "POST":
        # Extract inputs — MUST match feature order used in training
        # Example fields — change names/order to match your training features
        applicant_income = _safe_float(request.POST.get("applicant_income"))
        coapplicant_income = _safe_float(request.POST.get("coapplicant_income"))
        loan_amount = _safe_float(request.POST.get("loan_amount"))
        loan_term = _safe_float(request.POST.get("loan_term"))
        credit_history = _safe_float(request.POST.get("credit_history", 1.0))

        # Build feature vector in same order/format as the model expects
        features = [applicant_income, coapplicant_income, loan_amount, loan_term, credit_history]

        if LOAN_MODEL is None:
            error = "Model not loaded. Check ML/loan_model.pkl path and server logs."
        else:
            try:
                # If model expects numpy array/scaled/encoded input, apply same transformations here
                pred = LOAN_MODEL.predict([features])
                # If classifier returning label or probability adjust accordingly:
                result = pred[0]
            except Exception as ex:
                error = f"Prediction failed: {ex}"

    return render(request, "dashboard.html", {"prediction": result, "predict_error": error})

