from django.urls import path
from .views import womans_clothes,mans_clothes,index,contact,computer,sikl,biggest, ComputerCreateView,ComputerUpdateView,ComputerDeleteView,category
urlpatterns = [
    path('', index, name='index'),
    path('contact/', contact, name='contact'),
    path('computers/', computer, name='computers'),
    path('womans-clothes/', womans_clothes, name='womans_clothes'),
    path('mans-clothes/', mans_clothes, name='mans_clothes'),
    path('sikl/', sikl, name='sikl'),

path('biggest/<int:id>/', biggest, name='biggest'),
    path('comp-create/', ComputerCreateView.as_view(), name='comp-create'),
    path('comp-update/<int:pk>/', ComputerUpdateView.as_view(), name='comp-update'),
    path('comp-delete/<int:pk>/', ComputerDeleteView.as_view(), name='comp-delete'),
    path('category/<int:id>/', category, name='category'),
]