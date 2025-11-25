from django.db.models.signals import post_migrate
from django.contrib.auth import get_user_model
from django.dispatch import receiver

User = get_user_model()

@receiver(post_migrate)
def create_default_admin(sender, **kwargs):
    # Run only for your app (avoid duplicate creation)
    if sender.name != "mainapp":
        return

    # If admin already exists → do nothing
    if User.objects.filter(username="admin").exists():
        return

    # Create admin user
    User.objects.create_superuser(
        username="admin",
        password="admin123",
        email="admin@example.com"
    )

    print("✔ Default admin (admin/admin123) created.")
