from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Skill

@receiver(post_save, sender=Skill)
def skill_created(sender, instance, created, **kwargs):
    if created:
        print("New skill added:", instance.name)