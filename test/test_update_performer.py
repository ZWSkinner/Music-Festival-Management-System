import pytest

from performer import update_performer

def test_update_performer(monkeypatch, capsys):
    performers = {
        "Peter Jackson":{
            "genre": "hip hop",
            "Contact Detail": "0798346739",
        }
    }

    inputs = iter(["Peter Jackson", "jazz", "0776459832"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    result = update_performer(performers)
    captured = capsys.readouterr()

    assert result ["Peter Jackson"]["genre"] == "jazz"
    assert result ["Peter Jackson"]["Contact Detail"] == "0776459832"

    assert "Record for Peter Jackson has been successfully updated." in captured.out
