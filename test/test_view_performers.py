import pytest


from performer import view_performers

def test_view_existing_performers(monkeypatch, capsys):
    performers = {
        "Peter Jackson":{
            "genre": "hip hop",
            "Contact Detail": "0798346739",
        }
    }
    
    inputs = iter(["2", "Peter Jackson", "3"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    
    view_performers(performers)
    captured = capsys.readouterr()
    
    assert "Name: Peter Jackson" in captured.out
    assert "Genre: hip hop" in captured.out
    assert "Contact Detail: 0798346739" in captured.out
    
    
def test_view_all_performers(monkeypatch, capsys):
    
    #arranging two performers in a dictionary
    
    performers = {
        "Peter Jackson":{
            "genre": "hip hop",
            "Contact Detail": "0798346739",
        },
        "Taylor Swift": {
            "genre": "pop",
            "Contact Detail": "0798346739",
        }
    }
    
    #the test here uses monkeypatch to choose option 1 for viewing all performers and then option 3 to exit
    inputs =iter(["1", "3"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    
    view_performers(performers)
    captured = capsys.readouterr()
    
    assert "Name: Peter Jackson" in captured.out
    assert "Genre: hip hop" in captured.out
    assert "Contact Detail: 0798346739" in captured.out
    assert "Name: Taylor Swift" in captured.out
    assert "Genre: pop" in captured.out
    assert "Contact Detail: 0798346739" in captured.out
    