import uuid
from django.db import models

veh = 'Vehiculo'
emp = 'Empleado'
tri = 'Tributo'
pen = 'Pendiente'
apr = 'Aprobado'
rec = 'Rechazado'

entity_choices = (
    (veh, 'VEHICULO'),
    (emp, 'EMPLEADO'),
    (tri, 'TRIBUTO'),
)

state_choices = (
    (pen, 'PENDIENTE'),
    (apr, 'APROBADO'),
    (rec, 'RECHAZADO'),
)

# Create your models here.
class Company(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=100, blank=False, null=False)

    def __str__(self):
        return self.name

class Entity(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    entity_type = models.CharField(max_length=10, choices=entity_choices, null = False)

    def __str__(self):
        return self.entity_type

class User(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=250, blank=False, null=False)
    company_id = models.ForeignKey(Company, on_delete=models.CASCADE, null=False)
    entity_id = models.ForeignKey(Entity, on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return self.name


class File(models.Model):
    name = models.CharField(max_length=260, null=False)
    type = models.CharField(max_length=50, blank=False, null=False)
    size = models.IntegerField(blank=False, null=False)
    mime_type = models.CharField(max_length=100, blank=False, null=False)
    hash = models.CharField(max_length=50, blank=False, null=False)
    user_id = models.ForeignKey(User, on_delete=models.SET_NULL, null = True)
    state = models.CharField(max_length=10, choices=state_choices, null = True)

    def __str__(self):
        return self.name