from django.test import TestCase
from django.utils.timezone import now
from orders.models import OrderModel

class OrderTestCase(TestCase):
    pass
    def setUp(self):
        OrderModel.objects.create(number="000011", date=now(), comment="Теst comment")

    def test_order_can_speak(self):
        order = OrderModel.objects.get(number="000011")
        self.assertEqual(order.date, now().date())

        
