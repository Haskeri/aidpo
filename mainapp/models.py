from django.db import models
from django.utils import timezone


class ComputerSale(models.Model):
    class PaymentMethod(models.TextChoices):
        CASH = 'cash', 'Наличные'
        CARD = 'card', 'Карта'
        TRANSFER = 'transfer', 'Перевод'
        CREDIT = 'credit', 'Кредит'

    order_number = models.CharField(max_length=20, unique=True, verbose_name='Номер заказа')
    customer_name = models.CharField(max_length=120, verbose_name='Покупатель')
    pc_model = models.CharField(max_length=120, verbose_name='Модель ПК')
    cpu_model = models.CharField(max_length=80, verbose_name='Процессор')
    ram_gb = models.PositiveIntegerField(verbose_name='ОЗУ (ГБ)')
    storage_gb = models.PositiveIntegerField(verbose_name='Накопитель (ГБ)')
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Цена')
    payment_method = models.CharField(
        max_length=20,
        choices=PaymentMethod.choices,
        default=PaymentMethod.CARD,
        verbose_name='Способ оплаты',
    )
    is_corporate_client = models.BooleanField(default=False, verbose_name='Юридическое лицо')
    sold_at = models.DateTimeField(default=timezone.now, verbose_name='Дата продажи')

    class Meta:
        ordering = ['-sold_at']
        verbose_name = 'Продажа ПК'
        verbose_name_plural = 'Продажи ПК'

    def __str__(self) -> str:
        return f'{self.order_number} | {self.pc_model} | {self.customer_name}'
