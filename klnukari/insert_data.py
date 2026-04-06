import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'klnukari.settings')
django.setup()

from employerapp.models import Employerdeatile

# Insert test data
emp1 = Employerdeatile(
    empid='101',
    empname='Sathwik',
    emploc='Eluru',
    empphone='7995434739',
    empemail='saisathwik0739@gmail.com'
)
emp1.save()

emp2 = Employerdeatile(
    empid='102',
    empname='John Doe',
    emploc='Hyderabad',
    empphone='9876543210',
    empemail='john@example.com'
)
emp2.save()

emp3 = Employerdeatile(
    empid='103',
    empname='Jane Smith',
    emploc='Bangalore',
    empphone='9123456789',
    empemail='jane@example.com'
)
emp3.save()

print("✓ 3 records inserted successfully into PostgreSQL!")
print("\nRecords:")
for emp in Employerdeatile.objects.all():
    print(f"  ID: {emp.empid}, Name: {emp.empname}, Location: {emp.emploc}")
