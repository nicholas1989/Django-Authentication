from django.conf import settings
from django.conf.urls.static import static
from rest_framework.authtoken import views
from django.contrib import admin
from django.urls import path, include
from core.views import home, MySignupView, HomeView


urlpatterns = [
    path('admin/', admin.site.urls),
    
        # 3rd party authentication - Django allauth urls
    path('api-auth/', include('rest_framework.urls')),
    path('api-token-auth/', views.obtain_auth_token),
    path('dj-rest-auth/', include('dj_rest_auth.urls')),
    path('dj-rest-auth/registration/', include('dj_rest_auth.registration.urls')),
    path('accounts/', include('allauth.urls')),
    path('json/', HomeView.as_view(), name='home-json'),
    
        # Custom auth signup view
    path('signup/', MySignupView.as_view(), name='signup'),
    
        # Built-in auth views
    #path('accounts/', include('django.contrib.auth.urls')), 
    
    path('', home, name='home'),
]

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL,
                          document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL,
                          document_root=settings.MEDIA_ROOT)
