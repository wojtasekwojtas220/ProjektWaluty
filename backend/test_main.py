from fastapi.testclient import TestClient
from main import app
from unittest.mock import patch

client = TestClient(app)

def test_read_currencies_empty():
    """Testuje czy endpoint /currencies działa (nawet jak baza pusta)."""
    response = client.get("/currencies")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

@patch("requests.get")
def test_fetch_nbp_mock(mock_get):
    """Testuje endpoint fetch z mockowaniem NBP API."""
    # Mockujemy odpowiedź z NBP
    mock_response = {
        "table": "A",
        "no": "001/A/NBP/2024",
        "effectiveDate": "2024-01-01",
        "rates": [
            {"currency": "dolar amerykański", "code": "USD", "mid": 3.99},
            {"currency": "euro", "code": "EUR", "mid": 4.35}
        ]
    }
    mock_get.return_value.status_code = 200
    mock_get.return_value.json.return_value = [mock_response]

    # Wywołujemy nasz endpoint
    response = client.post("/currencies/fetch")
    
    assert response.status_code == 200
    assert "Pobrano i zapisano" in response.json()["message"]