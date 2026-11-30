from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import send_mail
from django.contrib.auth.models import User, Group
from django.contrib.auth.tokens import default_token_generator
from django.conf import settings



@receiver(post_save, sender=User)
def user_confarmation(sender, instance, created, **kwargs):
    if created:
        # Send a confirmation email to the user
        token=default_token_generator.make_token(instance)
        activation_link = f"{settings.FRONTEND_URL}/users/activate/{instance.id}/{token}/"
        
        subject = "Account Activation Link"
        message = f"Hi {instance.username},\n\nPlease click the following link to activate your account:\n{activation_link}\n\nThank you!"
        recipient_list = [instance.email]
        from_email = settings.MAILERS["default"]["OPTIONS"]["username"]
        
        try:
            send_mail(subject, message, from_email, recipient_list)
        except Exception as e:
            print(f"Error sending email to {instance.email}: {str(e)}")
            
            
            
            
            
            
            
@receiver(post_save, sender=User)
def set_user_role(sender, instance, created, **kwargs):
    if created:
        user_group, created = Group.objects.get_or_create(name='user')
        instance.groups.add(user_group)
        instance.save()