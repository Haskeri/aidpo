from decimal import Decimal

from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import ComputerSale


class ComputerSaleApiTests(APITestCase):
    def setUp(self):
        self.sale = ComputerSale.objects.create(
            order_number='ORD-000001',
            customer_name='Иван Иванов',
            pc_model='Lenovo Legion T5',
            cpu_model='AMD Ryzen 7 7800X3D',
            ram_gb=32,
            storage_gb=1024,
            price=Decimal('149999.99'),
            payment_method=ComputerSale.PaymentMethod.CARD,
        )

    def test_list_sales(self):
        url = reverse('pc-sale-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_create_sale(self):
        url = reverse('pc-sale-list')
        payload = {
            'order_number': 'ORD-000002',
            'customer_name': 'Петр Петров',
            'pc_model': 'ASUS ROG Strix',
            'cpu_model': 'Intel Core i7-14700K',
            'ram_gb': 16,
            'storage_gb': 512,
            'price': '119990.00',
            'payment_method': ComputerSale.PaymentMethod.CASH,
            'is_corporate_client': False,
        }
        response = self.client.post(url, payload, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(ComputerSale.objects.count(), 2)

    def test_update_sale(self):
        url = reverse('pc-sale-detail', kwargs={'pk': self.sale.pk})
        response = self.client.patch(url, {'ram_gb': 64}, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.sale.refresh_from_db()
        self.assertEqual(self.sale.ram_gb, 64)

    def test_delete_sale(self):
        url = reverse('pc-sale-detail', kwargs={'pk': self.sale.pk})
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(ComputerSale.objects.count(), 0)

# Create your tests here.
