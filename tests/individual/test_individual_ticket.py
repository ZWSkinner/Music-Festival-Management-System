# Tests for core individual functionality

import pytest
import sys
sys.path.append("src")

import ticket_management
from ticket_management import ticket_record, current_ticket

def test_create_ticket_normal():
    result = ticket_management.create_ticket("special", 8.00, 500)
    assert result == "ticket created successfully"

def test_read_ticket_normal():
    result = ticket_management.read_ticket()
    assert result == "tickets displayed successfully"

def test_update_ticket_normal():
    result = ticket_management.update_ticket("special")
    assert result == "ticket updated successfully"

def test_delete_ticket_normal():
    result = ticket_management.delete_ticket("special")
    assert result == "ticket deleted successfully"

def test_buy_ticket_normal():
    result = ticket_management.buy_ticket("standard")
    assert result == "ticket bought successfully"



def test_create_ticket_boundary():
    result = ticket_management.create_ticket("special", 8.00, 500)
    assert result == "ticket created successfully"

def test_read_ticket_boundary():
    result = ticket_management.read_ticket()
    assert result == "tickets displayed successfully"

def test_update_ticket_boundary():
    result = ticket_management.update_ticket("special")
    assert result == "ticket updated successfully"

def test_delete_ticket_boundary():
    result = ticket_management.delete_ticket("special")
    assert result == "ticket deleted successfully"

def test_buy_ticket_boundary():
    result = ticket_management.buy_ticket("standard")
    assert result == "ticket bought successfully"


"""
def test_create_ticket_erroneous():


def test_read_ticket_erroneous():


def test_update_ticket_erroneous():


def test_delete_ticket_erroneous():


def test_buy_ticket_erroneous():



def test_create_ticket_missing():


def test_read_ticket_missing():


def test_update_ticket_missing():


def test_delete_ticket_missing():


def test_buy_ticket_missing():

"""