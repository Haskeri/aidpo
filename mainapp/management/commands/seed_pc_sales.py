import random
from decimal import Decimal

from django.core.management.base import BaseCommand
from django.utils import timezone
from faker import Faker

from mainapp.models import ComputerSale


class Command(BaseCommand):
    help = 'Генерирует тестовые данные для продаж ПК'

    def add_arguments(self, parser):
        parser.add_argument('--count', type=int, default=30, help='Количество записей для генерации')

    def handle(self, *args, **options):
        fake = Faker('ru_RU')
        count = options['count']
        tz = timezone.get_current_timezone()

        pc_models = [
            'ASUS ROG Strix',
            'Lenovo Legion T5',
            'Acer Predator Orion',
            'MSI Aegis',
            'HP Omen 40L',
            'Dell XPS Desktop',
            'Custom Build',
        ]
        cpu_models = [
            'Intel Core i5-14600K',
            'Intel Core i7-14700K',
            'AMD Ryzen 5 7600X',
            'AMD Ryzen 7 7800X3D',
            'AMD Ryzen 9 7900X',
        ]
        ram_options = [8, 16, 32, 64]
        storage_options = [256, 512, 1024, 2048]

        created = 0
        for _ in range(count):
            order_number = f'ORD-{fake.unique.bothify(text="######").upper()}'
            base_price = random.randint(45000, 260000)
            cents = random.choice([0, 50, 99])
            price = Decimal(base_price) + (Decimal(cents) / Decimal(100))
            sold_at = fake.date_time_between(start_date='-180d', end_date='now', tzinfo=tz)

            ComputerSale.objects.create(
                order_number=order_number,
                customer_name=fake.name(),
                pc_model=random.choice(pc_models),
                cpu_model=random.choice(cpu_models),
                ram_gb=random.choice(ram_options),
                storage_gb=random.choice(storage_options),
                price=price,
                payment_method=random.choice(ComputerSale.PaymentMethod.values),
                is_corporate_client=random.choice([True, False]),
                sold_at=sold_at,
            )
            created += 1

        self.stdout.write(self.style.SUCCESS(f'Успешно создано {created} записей о продажах ПК'))
