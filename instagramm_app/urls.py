from django.urls import path, include
from .views import (UserProfileViewSet,CityViewSet,FollowViewSet,PostContentViewSet,
                    PostLikeViewSet,HashtagViewSet,ReviewViewSet,ReviewLikeViewSet,
                    PostListAPIView,PostDetailAPIView,RegisterView,LogoutView,LoginView)
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
    TokenVerifyView)
from rest_framework.routers import SimpleRouter
router = SimpleRouter()
router.register(r'user',UserProfileViewSet)
router.register(r'city',CityViewSet)
router.register(r'follow',FollowViewSet)
router.register(r'post_content',PostContentViewSet)
router.register(r'post_like',PostLikeViewSet)
router.register(r'hashtag',HashtagViewSet)
router.register(r'review',ReviewViewSet)
router.register(r'review_like',ReviewLikeViewSet)


urlpatterns = [
    path('', include(router.urls)),
    path('post/', PostListAPIView.as_view(), name='post-list'),
    path('post/<int:pk>/', PostDetailAPIView.as_view(), name='post-detail'),
    path('register/', RegisterView.as_view(), name='register_list'),
    path('login/',  LoginView.as_view(), name='login_list'),
    path('logout/', LogoutView.as_view(), name='logout_list'),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/token/verify/', TokenVerifyView.as_view(), name='token_verify'),

]