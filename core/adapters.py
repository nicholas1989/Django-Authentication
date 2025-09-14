from allauth.account.adapter import DefaultAccountAdapter
from django.conf import settings


class NoUsernameAccountAdapter(DefaultAccountAdapter):
    pass