import pytest


from performer import delete_performer

def test_delete_performer(monkeypatch, capsys):
    performers = {
            "Peter Jackson":{
                "genre": "hip hop",
                "Contact Detail": "0798346739",
            }
        }
    
    inputs = iter(["Peter Jackson"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    
    result = delete_performer(performers)
    captured = capsys.readouterr()
    
    assert "Peter Jackson" not in result
    assert result == {}

    assert "Record for Peter Jackson has been deleted successfully." in captured.out