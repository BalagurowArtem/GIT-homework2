from django.core.management.base import BaseCommand
from core.models import Master, Service, Order


class Command(BaseCommand):
    help = 'Load initial data'
    
    def handle(self, *args, **options):
        # Очистка старых данных
        Order.objects.all().delete()
        Service.objects.all().delete()
        Master.objects.all().delete()
        
        # Мастера (данные из HW №21.md)
        masters = [
            {"id": 1, "name": "Эльдар 'Бритва' Рязанов"},
            {"id": 2, "name": "Зоя 'Ножницы' Космодемьянская"},
            # ... добавьте всех мастеров
        ]
        
        for m in masters:
            Master.objects.create(**m)
        
        # Услуги
        services = [
            {"name": "Стрижка под 'Горшок'"},
            {"name": "Укладка 'Взрыв на макаронной фабрике'"},
            # ... все услуги
        ]
        
        for s in services:
            Service.objects.create(**s)
            
        # Заказы
        orders = [
            {
                "client_name": "Пётр 'Безголовый' Головин",
                "master": Master.objects.get(id=1),
                "date": "2025-03-20",
                "status": "new",
                "services": ["Стрижка под 'Горшок'", "Полировка лысины до блеска"]
            },
            # ... все заказы
        ]
        
        for o in orders:
            order = Order.objects.create(
                client_name=o['client_name'],
                master=o['master'],
                date=o['date'],
                status=o['status']
            )
            for service_name in o['services']:
                service = Service.objects.get(name=service_name)
                order.services.add(service)
        
        self.stdout.write(self.style.SUCCESS('Данные успешно загружены!'))