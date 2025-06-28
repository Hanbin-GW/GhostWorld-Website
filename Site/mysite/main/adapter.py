from allauth.account.adapter import DefaultAccountAdapter
from django.contrib.auth.models import Group
'''
class NoNewUsersAccountAdapter(DefaultAccountAdapter):

    def is_open_for_signup(self, request):
        sociallogin = getattr(request, 'sociallogin', None)
        if sociallogin:
            print("✅ 소셜 로그인 요청 → 가입 허용")
            return True
        print("⛔ 직접 가입 차단됨")
        return False

    def post_save(self, request, user, created):
        super().post_save(request, user, created)
        if created:
            Group.objects.get(name="User").user_set.add(user)
'''