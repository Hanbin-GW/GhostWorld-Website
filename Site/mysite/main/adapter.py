from allauth.account.adapter import DefaultAccountAdapter

class NoNewUsersAccountAdapter(DefaultAccountAdapter):
    def is_open_for_signup(self, request):
        # 디스코드 로그인만 허용 (소셜 로그인은 SocialLogin 객체가 있음)
        return hasattr(request, 'sociallogin')