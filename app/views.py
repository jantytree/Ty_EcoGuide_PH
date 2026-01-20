from django.shortcuts import render
from django.views.generic import TemplateView, ListView, DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_protect, ensure_csrf_cookie
from .models import EcoGuidePH

class HomePageView(TemplateView):
    template_name = "app/home.html"


class AboutPageView(TemplateView):
    template_name = "app/about.html"
def gallery(request):
    return render(request, 'app/gallery.html')

# NEW PAGES
class EcoTipsPageView(TemplateView):
    template_name = "app/eco_tips.html"


class RecyclingFinderPageView(TemplateView):
    template_name = "app/recycling_finder.html"


class MaterialsGuidePageView(TemplateView):
    template_name = "app/materials_guide.html"


class NewsListPageView(TemplateView):
    template_name = "app/news_list.html"


class CommunityPageView(TemplateView):
    template_name = "app/community.html"


class ResourcesPageView(TemplateView):
    template_name = "app/resources.html"


class ContactPageView(TemplateView):
    template_name = "app/contact.html"


# ECOGUIDE CRUD (KEEP)
class EcoGuidePHListView(ListView):
    model = EcoGuidePH
    template_name = "app/ecoguide_list.html"
    context_object_name = "eco_guides"

    def get_queryset(self):
        qs = super().get_queryset()
        q = self.request.GET.get("q", "").strip()
        if q:
            qs = qs.filter(name__icontains=q)
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["search_query"] = self.request.GET.get("q", "").strip()
        ctx["total_items"] = ctx["eco_guides"].count()
        return ctx


class EcoGuidePHDetailView(DetailView):
    model = EcoGuidePH
    context_object_name = "EcoGuidePH"
    template_name = "app/ecoguide_detail.html"


@method_decorator(ensure_csrf_cookie, name="dispatch")
@method_decorator(csrf_protect, name="dispatch")
class EcoGuidePHCreateView(LoginRequiredMixin, CreateView):
    model = EcoGuidePH
    fields = [
        "name", "category", "address", "city", "province", "contact",
        "latitude", "longitude",
    ]
    template_name = "app/ecoguide_create.html"
    success_url = reverse_lazy("ecoguide_list")
    login_url = "login"


@method_decorator(ensure_csrf_cookie, name="dispatch")
@method_decorator(csrf_protect, name="dispatch")
class EcoGuidePHUpdateView(LoginRequiredMixin, UpdateView):
    model = EcoGuidePH
    fields = [
        "name", "category", "address", "city", "province", "contact",
        "latitude", "longitude",
    ]
    template_name = "app/ecoguide_update.html"
    success_url = reverse_lazy("ecoguide_list")
    login_url = "login"


class EcoGuidePHDeleteView(LoginRequiredMixin, DeleteView):
    model = EcoGuidePH
    template_name = "app/ecoguide_delete.html"
    success_url = reverse_lazy("ecoguide_list")
    login_url = "login"
