from django.contrib import admin
from django.urls import path, include

from core import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('alunos/', include('alunos.urls', namespace='alunos')),
    path('professores/', include('professores.urls', namespace='professores')),
]
