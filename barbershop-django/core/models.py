from django.db import models

class Master(models.Model):
    name = models.CharField(max_length=100)
    
    class Meta:
        app_label = 'core'  # Явное указание метки приложения
    
    def __str__(self):
        return self.name

class Service(models.Model):
    name = models.CharField(max_length=100)
    
    class Meta:
        app_label = 'core'  # Обязательно для всех моделей
    
    def __str__(self):
        return self.name

class Order(models.Model):
    STATUS_CHOICES = [
        ('new', 'Новая'),
        ('confirmed', 'Подтвержденная'),
        ('cancelled', 'Отмененная'),
        ('completed', 'Выполненная'),
    ]
    
    client_name = models.CharField(max_length=100)
    services = models.ManyToManyField(Service)
    master = models.ForeignKey(Master, on_delete=models.CASCADE)
    date = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')
    
    class Meta:
        app_label = 'core'
    
    def __str__(self):
        return f"Заказ #{self.id} - {self.client_name}"