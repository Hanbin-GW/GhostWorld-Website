# main/adapter.py
from allauth.socialaccount.adapter import DefaultSocialAccountAdapter

class DebugSocialAdapter(DefaultSocialAccountAdapter):
    def pre_social_login(self, request, sociallogin):
        print("🔥 DEBUG: pre_social_login called")
        print("🔥 sociallogin.account.extra_data:", sociallogin.account.extra_data)
        print("🔥 sociallogin.account.provider:", sociallogin.account.provider)
        print("🔥 sociallogin.user:", sociallogin.user)
