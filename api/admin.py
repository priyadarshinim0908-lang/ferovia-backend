from django.contrib import admin
from .models import Product, Batch, BatchParameter, Alert

admin.site.register(Product)
admin.site.register(Batch)
admin.site.register(BatchParameter)
admin.site.register(Alert)