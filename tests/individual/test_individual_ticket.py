# Tests for core individual functionality

import pytest
import sys
sys.path.append("src/individual")

import ticket_management
from ticket_management import ticket_record, current_ticket

def test_create_ticket_normal():
    ticket_management.create_ticket("special", 8.00, 500)
    assert ticket_record.get("special") == {"name": "special", "price": 8.00, "quantity": 500}

def test_read_ticket_normal():
    result = ticket_management.read_ticket()
    assert result == "tickets displayed successfully"

def test_update_ticket_normal():
    ticket_management.update_ticket("special",15.00,40)
    assert ticket_record.get("special") == {"name": "special", "price": 15.00, "quantity": 40}

def test_delete_ticket_normal():
    ticket_management.delete_ticket("special")
    assert ticket_record.get("special") is None



def test_create_ticket_boundary():
    ticket_management.create_ticket("special", 8.00, 500)
    assert ticket_record.get("special") == {"name": "special", "price": 8.00, "quantity": 500}

def test_read_ticket_boundary():
    result = ticket_management.read_ticket()
    assert result == "tickets displayed successfully"

def test_update_ticket_boundary():
    ticket_management.update_ticket("special",15.00,40)
    assert ticket_record.get("special") == {"name": "special", "price": 15.00, "quantity": 40}

def test_delete_ticket_boundary():
    ticket_management.delete_ticket("special")
    assert ticket_record.get("special") is None


"""
def test_create_ticket_erroneous():


def test_read_ticket_erroneous():


def test_update_ticket_erroneous():


def test_delete_ticket_erroneous():





def test_create_ticket_missing():


def test_read_ticket_missing():


def test_update_ticket_missing():


def test_delete_ticket_missing():



"""