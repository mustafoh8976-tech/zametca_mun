from rest_framework.test import APITestCase


class DebtTests(APITestCase):
    def login(self, username):
        data = {'username': username, 'password': 'Qarz-2026-daftar'}
        self.assertIn('message', self.client.post('/accounts/register/', data).data)
        tokens = self.client.post('/accounts/login/', data).data
        self.client.credentials(HTTP_AUTHORIZATION='Bearer ' + tokens['access'])
        return tokens

    def setUp(self):
        self.tokens = self.login('ali')
        self.url = f"/debtors/{self.client.post('/debtors/', {'name': 'Друг', 'phone': '900000000', 'srok': '2027-01-15'}).data['id']}/"

    def test_plus_minus_show(self):
        self.client.post(self.url + 'plus/', {'amount': '500'})
        response = self.client.post(self.url + 'minus/', {'amount': '200.50'})
        self.assertEqual(response.data['balance'], '299.50')

        self.assertEqual(self.client.get('/debtors/').data[0]['balance'], '299.50')
        self.assertEqual(len(self.client.get(self.url).data['operations']), 2)

    def test_cannot_return_more_than_debt(self):
        self.client.post(self.url + 'plus/', {'amount': '100'})
        self.assertIn('error', self.client.post(self.url + 'minus/', {'amount': '101'}).data)
        self.assertEqual(self.client.get(self.url).data['balance'], '100.00')

    def test_bad_amount(self):
        for amount in ('0', '-5', 'abc', ''):
            self.assertIn('amount', self.client.post(self.url + 'plus/', {'amount': amount}).data)
        self.assertEqual(self.client.get(self.url).data['operations'], [])

    def test_other_user_has_no_access(self):
        self.login_as_other()
        self.assertEqual(self.client.get('/debtors/').data, [])
        self.assertEqual(self.client.get(self.url).status_code, 404)
        self.assertIn('error', self.client.post(self.url + 'plus/', {'amount': '5'}).data)

    def login_as_other(self):
        self.client.credentials()
        self.login('vali')

    def test_login_required(self):
        self.client.credentials()
        self.assertEqual(self.client.get('/debtors/').status_code, 401)

    def test_logout(self):
        data = {'refresh': self.tokens['refresh']}
        self.assertEqual(self.client.post('/accounts/logout/', data).status_code, 200)
        self.assertEqual(self.client.post('/accounts/refresh/', data).status_code, 401)

    def test_wrong_password(self):
        response = self.client.post('/accounts/login/', {'username': 'ali', 'password': 'wrong'})
        self.assertIn('error', response.data)
        self.assertNotIn('access', response.data)
