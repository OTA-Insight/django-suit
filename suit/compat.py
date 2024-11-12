"""
This file exists to contain all Django and Python compatibility issues.
In order to avoid circular references, nothing should be imported from suit lib.

Based on:
https://github.com/django-debug-toolbar/django-debug-toolbar/blob/master/debug_toolbar/compat.py

"""

import django

try:
    from importlib import import_module
except ImportError:  # python = 2.6
    pass  # Django < 1.9

if django.VERSION[:2] < (1, 5):
    pass
else:
    pass

try:
    from django.contrib.contenttypes import admin as ct_admin
except ImportError:
    pass  # Django < 1.8

if django.VERSION[:2] < (1, 8):
    from django.template import Context

    tpl_context_class = Context
else:
    tpl_context_class = dict
