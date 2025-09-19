from django.urls import path
from ad.views import AdList, AdsByCity, AdsByCategory, AdDeleteView, AdCreateView

urlpatterns = [
    path("", AdList.as_view()),
    path("create-ad/", AdCreateView.as_view()),
    path("<str:city>/", AdsByCity.as_view()),
    path("category/<str:category_name>/", AdsByCategory.as_view()),
    path("delete/<int:ad_id>/", AdDeleteView.as_view()),
]