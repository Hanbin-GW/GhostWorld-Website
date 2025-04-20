from allauth.account.adapter import DefaultAccountAdapter

class NoNewUsersAccountAdapter(DefaultAccountAdapter):
    def is_open_for_signup(self, request):
        # 소셜 로그인일 경우에만 가입 허용
        return hasattr(request, 'sociallogin')
