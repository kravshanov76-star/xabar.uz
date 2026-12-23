from django.urls import path

from newsapp.views import (
    NewsListView,
    NewsDetailView,
    NewsDelete,
    NewsCreate,
    NewsUpdate,
)

urlpatterns = [
    path('', NewsListView.as_view(), name='list'),
    path('yangilik/<int:pk>/', NewsDetailView.as_view(), name='detail'),
    path('qoshish/', NewsCreate.as_view(), name='create'),
    path('yangilash/<int:pk>/', NewsUpdate.as_view(), name='update'),
    path('ochirish/<int:pk>/', NewsDelete.as_view(), name='delete'),
]