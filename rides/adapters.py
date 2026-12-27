from allauth.core.exceptions import ImmediateHttpResponse
from allauth.socialaccount.adapter import DefaultSocialAccountAdapter
from django.http import HttpResponseForbidden


class BitsOnlyAdapter(DefaultSocialAccountAdapter):
    def pre_social_login(self, request, sociallogin):
        email = sociallogin.user.email.lower()
        if not email.endswith("@pilani.bits-pilani.ac.in"):
            raise ImmediateHttpResponse(HttpResponseForbidden("BITS accounts only"))
    def save_user(self, request, sociallogin, form=None):
        user = super().save_user(request, sociallogin, form)
        user.joining_year = int(user.email[1:4])
        user.save()
        return user