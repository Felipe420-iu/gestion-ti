from django.db import models


class Equipo(models.Model):
    TIPO_CHOICES = [
        ('PC', 'PC'),
        ('PORTATIL', 'Portátil'),
        ('IMPRESORA', 'Impresora'),
        ('OTRO', 'Otro'),
    ]

    ESTADO_CHOICES = [
        ('ACTIVO', 'Activo'),
        ('INACTIVO', 'Inactivo'),
        ('MANTENIMIENTO', 'Mantenimiento'),
        ('DADO_DE_BAJA', 'Dado de baja'),
    ]

    serial = models.CharField(max_length=100, unique=True, verbose_name='Serial')
    marca = models.CharField(max_length=100, verbose_name='Marca')
    modelo = models.CharField(max_length=100, verbose_name='Modelo')
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES, verbose_name='Tipo')
    usuarioAsignado = models.CharField(max_length=150, verbose_name='Usuario Asignado')
    area = models.CharField(max_length=100, verbose_name='Área')
    fechaEntrega = models.DateField(verbose_name='Fecha de Entrega')
    estado = models.CharField(max_length=20, choices=ESTADO_CHOICES, default='ACTIVO', verbose_name='Estado')

    class Meta:
        verbose_name = 'Equipo'
        verbose_name_plural = 'Equipos'
        ordering = ['-fechaEntrega']

    def __str__(self):
        return f'{self.marca} {self.modelo} - {self.serial}'
