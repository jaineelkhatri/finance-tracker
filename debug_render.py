
import os
import django
from django.template.loader import render_to_string
from django.conf import settings

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'finance_project.settings')
django.setup()

try:
    # Try rendering the signup template
    # We need a dummy form for context
    from allauth.account.forms import SignupForm
    form = SignupForm()
    
    context = {'form': form}
    output = render_to_string('account/signup.html', context)
    
    print("Template rendered successfully.")
    print("Checking for raw render_field tags...")
    if "{% render_field" in output:
        print("FAIL: Found raw {% render_field %} tag in output!")
        # Print snippet
        start = output.find("{% render_field")
        print(output[start:start+100])
    else:
        print("SUCCESS: No raw tags found.")
        print("Snippet of rendered username field:")
        if 'name="username"' in output:
             start = output.find('name="username"')
             # trace back to opening tag
             tag_start = output.rfind('<input', 0, start)
             print(output[tag_start:start+100])
        else:
             print("Warning: username field not found in output.")

except Exception as e:
    print(f"Error rendering template: {e}")
