"""
models for customers
"""
from django.db import models
from django_tenants.models import TenantMixin,DomainMixin


class Client(TenantMixin ):

    name = models.CharField(max_length=255)
    paid_until = models.DateTimeField(null=True, blank=True)
    on_trial= models.BooleanField(default=False)
    created_on = models.DateField(auto_now_add=True)

    auto_create_schema = True


class Domain(DomainMixin):
    pass
