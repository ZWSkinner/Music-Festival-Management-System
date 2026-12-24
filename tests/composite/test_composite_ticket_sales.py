import pytest
import sys
sys.path.append("src/composite")

import ticket_sales
from ticket_sales import ticket_record, current_ticket

def test_buy_ticket_normal():
    result = ticket_sales.buy_ticket("standard")
    assert result == "ticket bought successfully"

def test_buy_ticket_boundary():
    result = ticket_sales.buy_ticket("standard")
    assert result == "ticket bought successfully"