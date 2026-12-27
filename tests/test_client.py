from unittest import TestCase
from unittest.mock import Mock

import requests
from prepaynation_sdk.client import PrepayNationClient


class BalanceTests(TestCase):
    def setUp(self):
        self.session = Mock()
        self.client = PrepayNationClient("fixture", "demo", session=self.session)

    def test_invalid_json_returns_existing_error_shape(self):
        response = requests.Response()
        response.status_code = 200
        response._content = b"unavailable"
        self.session.request.return_value = response
        self.assertEqual(self.client.get_balance(), {
            "error": "Réponse invalide (non JSON)", "raw": "unavailable"
        })

    def test_balance_uses_sandbox(self):
        response = self.session.request.return_value
        response.status_code = 200
        response.json.return_value = {"balance": 12}
        self.assertEqual(self.client.get_balance(), {"balance": 12})
        self.assertEqual(self.session.request.call_args[1]["url"],
                         "https://sandbox.valuetopup.com/api/v2/account/balance")
