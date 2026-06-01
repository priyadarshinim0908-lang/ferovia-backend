from django.db import models
from django.contrib.auth.models import User

class Product(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    category = models.CharField(max_length=200)
    organism = models.CharField(max_length=200)
    target_yield = models.FloatField()
    yield_unit = models.CharField(max_length=50, default='%')
    status = models.CharField(max_length=50, default='Active')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Batch(models.Model):
    STATUS_CHOICES = [
        ('Running', 'Running'),
        ('Completed', 'Completed'),
        ('Failed', 'Failed'),
    ]
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    batch_id = models.CharField(max_length=100)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Running')
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    yield_value = models.FloatField(null=True, blank=True)
    batch_cost = models.FloatField(null=True, blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.batch_id

class BatchParameter(models.Model):
    batch = models.OneToOneField(Batch, on_delete=models.CASCADE, related_name='parameters')
    ph = models.FloatField()
    temperature = models.FloatField()
    inoculum_pct = models.FloatField()
    incubation_hours = models.FloatField()
    agitation_rpm = models.FloatField(null=True, blank=True)
    dissolved_oxygen = models.FloatField(null=True, blank=True)
    carbon_source = models.CharField(max_length=200, blank=True)
    carbon_conc = models.FloatField(null=True, blank=True)
    nitrogen_source = models.CharField(max_length=200, blank=True)
    volume_litres = models.FloatField(null=True, blank=True)
    biomass = models.FloatField(null=True, blank=True)
    purity = models.FloatField(null=True, blank=True)
    productivity = models.FloatField(null=True, blank=True)

    def __str__(self):
        return f"Params for {self.batch.batch_id}"

class Alert(models.Model):
    TYPE_CHOICES = [
        ('warning', 'Warning'),
        ('danger', 'Danger'),
        ('success', 'Success'),
        ('info', 'Info'),
    ]
    batch = models.ForeignKey(Batch, on_delete=models.CASCADE, null=True, blank=True)
    alert_type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    title = models.CharField(max_length=300)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title