# test_white_box.py
import pytest
from bank_app import deposit, withdraw, transfer, calculate_interest

# -------------------- Deposit White-Box --------------------
def test_deposit_positive_branch():
    assert deposit(1000, 500) == 1500

def test_deposit_negative_branch():
    with pytest.raises(ValueError):
        deposit(1000, 0)  # Triggers if amount <= 0

# -------------------- Withdraw White-Box --------------------
def test_withdraw_positive_branch():
    assert withdraw(1000, 500) == 500

def test_withdraw_negative_branch_zero_amount():
    with pytest.raises(ValueError):
        withdraw(1000, 0)

def test_withdraw_negative_branch_insufficient():
    with pytest.raises(ValueError):
        withdraw(500, 600)

# -------------------- Transfer White-Box --------------------
def test_transfer_success_path():
    from_balance, to_balance = transfer(1000, 500, 300)
    assert from_balance == 700 and to_balance == 800

def test_transfer_negative_amount():
    with pytest.raises(ValueError):
        transfer(1000, 500, -100)

def test_transfer_insufficient_balance():
    with pytest.raises(ValueError):
        transfer(500, 500, 600)

# -------------------- Interest Calculation White-Box --------------------
def test_interest_normal():
    result = calculate_interest(1000, 5, 2)
    assert result == pytest.approx(1000 * (1 + 0.05) ** 2)

def test_interest_negative_balance():
    with pytest.raises(ValueError):
        calculate_interest(-1000, 5, 2)

def test_interest_negative_rate():
    with pytest.raises(ValueError):
        calculate_interest(1000, -5, 2)
