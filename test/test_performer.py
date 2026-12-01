import pytest

from performer import add, add_performer, record

@pytest.mark.parametrize(
    "answers, expected",
    
    [(["Chris", "rock", "0798346739"],
      {"Chris": {
          "genre": "rock",
          "Contact Detail": "0798346739",
      }},),
    ],
)


def test_add_performer(monkeypatch, answers, expected):
    record.clear()
    input_values = iter(answers)
    monkeypatch.setattr("builtins.input", lambda _prompt: next(input_values))
    
    result = add_performer()
    
    assert result == expected
    