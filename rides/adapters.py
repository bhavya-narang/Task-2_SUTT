from allauth.core.exceptions import ImmediateHttpResponse
from allauth.socialaccount.adapter import DefaultSocialAccountAdapter
from django.http import HttpResponseForbidden


class BitsOnlyAdapter(DefaultSocialAccountAdapter):
    def pre_social_login(self, request, sociallogin):
        email = sociallogin.user.email.lower()
        if not email.endswith("@pilani.bits-pilani.ac.in"):
            raise ImmediateHttpResponse(HttpResponseForbidden("BITS accounts only"))