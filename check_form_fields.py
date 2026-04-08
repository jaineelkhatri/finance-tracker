import os
import django
from django.conf import settings

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'finance_project.settings')
django.setup()

from allauth.account.forms import SignupForm

form = SignupForm()
print("Form fields:")
for field in form.fields:
    print(f"- {field}: required={form.fields[field].required}")

print("\nSimulating invalid submission (empty):")
form_data = {}
form = SignupForm(data=form_data)
if not form.is_valid():
    print("Errors:", form.errors)
else:
    print("Form is valid (unexpected for empty data)")

print("\nSimulating valid submission (testuser/password123):")
form_data = {
    'username': 'testuser_repro',
    'email': 'test@example.com',
    'password': 'password123', # Try standard field name first?
    'password1': 'password123',
    'password2': 'password123', # Try standard field name first?
}
# We need to know the actual field names to construct data
# The loop above will tell us but we can't see it until next step.
# So I'll just dump the keys in the loop.
