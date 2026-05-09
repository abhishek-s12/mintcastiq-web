# mintcastiq_cli/django_init.py

import os
import sys
import django


def init_django():
    # Adjust this to your actual backend path
    sys.path.insert(0, "/opt/mintcastiq_web/backend")

    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "mintcastiq.settings")
    django.setup()
