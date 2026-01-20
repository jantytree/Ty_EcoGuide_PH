from django.urls import path
from . import views
from .views import (
    HomePageView, AboutPageView,
    EcoGuidePHListView, EcoGuidePHDetailView,
    EcoGuidePHCreateView, EcoGuidePHUpdateView,
    EcoGuidePHDeleteView,

    EcoTipsPageView,
    RecyclingFinderPageView,
    MaterialsGuidePageView,
    NewsListPageView,
    CommunityPageView,
    ResourcesPageView,
    ContactPageView,
)

urlpatterns = [
    path('', HomePageView.as_view(), name='home'),
    path('about/', AboutPageView.as_view(), name='about'),

    # NEW PAGES
    path('eco-tips/', EcoTipsPageView.as_view(), name='eco_tips'),
    path('recycling-finder/', RecyclingFinderPageView.as_view(), name='recycling_finder'),
    path('materials-guide/', MaterialsGuidePageView.as_view(), name='materials_guide'),
    path('news/', NewsListPageView.as_view(), name='news_list'),
    path('community/', CommunityPageView.as_view(), name='community'),
    path('resources/', ResourcesPageView.as_view(), name='resources'),
    path('contact/', ContactPageView.as_view(), name='contact'),
    path('gallery/', views.gallery, name='gallery'),
    # ECOGUIDE CRUD (KEEP)
    path('ecoguide/', EcoGuidePHListView.as_view(), name='ecoguide_list'),
    path('ecoguide/<int:pk>/', EcoGuidePHDetailView.as_view(), name='ecoguide_detail'),
    path('ecoguide/create/', EcoGuidePHCreateView.as_view(), name='ecoguide_create'),
    path('ecoguide/<int:pk>/edit/', EcoGuidePHUpdateView.as_view(), name='ecoguide_update'),
    path('ecoguide/<int:pk>/delete/', EcoGuidePHDeleteView.as_view(), name='ecoguide_delete'),
]
