from django.contrib.auth.models import Group, User
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = 'Create default roles and demo users (Admin/GiangVien/SinhVien).'

    def handle(self, *args, **options):
        role_names = ['Admin', 'GiangVien', 'SinhVien']
        role_map = {}

        for role_name in role_names:
            role, _ = Group.objects.get_or_create(name=role_name)
            role_map[role_name] = role

        users = [
            ('admin_demo', 'Admin', 'Admin@12345', True),
            ('giangvien_demo', 'GiangVien', 'Teacher@12345', False),
            ('sinhvien_demo', 'SinhVien', 'Student@12345', False),
        ]

        for username, role_name, password, is_staff in users:
            is_superuser = role_name == 'Admin'
            user, created = User.objects.get_or_create(
                username=username,
                defaults={
                    'is_staff': is_staff,
                    'is_superuser': is_superuser,
                    'email': f'{username}@example.edu.vn',
                },
            )
            if created:
                user.set_password(password)
                user.save()
            else:
                user.is_superuser = is_superuser
                user.is_staff = is_staff
                user.save()

            user.groups.clear()
            user.groups.add(role_map[role_name])

        self.stdout.write(self.style.SUCCESS('Roles and demo users are ready.'))
        self.stdout.write('admin_demo / Admin@12345')
        self.stdout.write('giangvien_demo / Teacher@12345')
        self.stdout.write('sinhvien_demo / Student@12345')
