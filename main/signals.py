from django.db.models.signals import post_save 
from django.contrib.auth.models import User
from django.dispatch import receiver
from .models import Profil,LProfil


@receiver(post_save, sender=User)
def create_profil(sender, instance, created, **kwargs):
    if created:
        Profil.objects.create(user=instance)


@receiver(post_save, sender=User)
def create_lprofil(sender, instance, created, **kwargs):
    if created:
        LProfil.objects.create(user=instance)


@receiver(post_save, sender=User)
def save_profil(sender, instance, **kwargs):
    instance.profil.save()



