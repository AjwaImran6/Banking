# test_black_box.py
import pytest
from bank_app import deposit, withdraw, transfer, calculate_interest, check_loan_eligibility

# -------------------- Deposit Tests --------------------
@pytest.mark.parametrize("balance, amount, expected", [
    (1000, 500, 1500),     # Normal positive deposit
    (0, 100, 100),         # Deposit to zero balance
])
def test_deposit_success(balance, amount, expected):
    assert deposit(balance, amount) == expected

@pytest.mark.parametrize("balance, amount", [
    (1000, 0),             # Zero deposit
    (1000, -500),          # Negative deposit
])
def test_deposit_failure(balance, amount):
    with pytest.raises(ValueError):
        deposit(balance, amount)

# -------------------- Withdraw Tests --------------------
@pytest.mark.parametrize("balance, amount, expected", [
    (1000, 500, 500),      # Normal withdraw
])
def test_withdraw_success(balance, amount, expected):
    assert withdraw(balance, amount) == expected

@pytest.mark.parametrize("balance, amount", [
    (1000, 0),             # Zero withdraw
    (1000, -100),          # Negative withdraw
    (500, 600),            # Withdraw more than balance
])
def test_withdraw_failure(balance, amount):
    with pytest.raises(ValueError):
        withdraw(balance, amount)

# -------------------- Transfer Tests --------------------
@pytest.mark.parametrize("balance_from, balance_to, amount, expected_from, expected_to", [
    (1000, 500, 300, 700, 800),   # Normal transfer
])
def test_transfer_success(balance_from, balance_to, amount, expected_from, expected_to):
    assert transfer(balance_from, balance_to, amount) == (expected_from, expected_to)

@pytest.mark.parametrize("balance_from, balance_to, amount", [
    (1000, 500, 0),    # Zero transfer
    (1000, 500, -100), # Negative transfer
    (500, 500, 600),   # Transfer more than balance
])
def test_transfer_failure(balance_from, balance_to, amount):
    with pytest.raises(ValueError):
        transfer(balance_from, balance_to, amount)

# -------------------- Interest Calculation Tests --------------------
@pytest.mark.parametrize("balance, rate, years, expected", [
    (1000, 5, 2, 1000 * (1 + 5/100) ** 2),
    (500, 3, 3, 500 * (1 + 3/100) ** 3),
])
def test_calculate_interest_success(balance, rate, years, expected):
    assert calculate_interest(balance, rate, years) == pytest.approx(expected)

@pytest.mark.parametrize("balance, rate, years", [
    (-1000, 5, 2),     # Negative balance
    (1000, -5, 2),     # Negative rate
])
def test_calculate_interest_failure(balance, rate, years):
    with pytest.raises(ValueError):
        calculate_interest(balance, rate, years)

# -------------------- Loan Eligibility Tests --------------------
@pytest.mark.parametrize("balance, credit_score, expected", [
    (6000, 700, True),   # Eligible
    (5000, 700, False),  # Balance not enough
    (6000, 650, False),  # Credit score not enough
])
def test_check_loan_eligibility(balance, credit_score, expected):
    assert check_loan_eligibility(balance, credit_score) == expected
