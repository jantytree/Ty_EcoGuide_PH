from django.db import models
from django.urls import reverse


class ArticleCategory(models.Model):
    name = models.CharField(max_length=120, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Material(models.Model):
    name = models.CharField(max_length=120, unique=True)
    description = models.TextField(blank=True)
    example_name = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return self.name


class EcoGuidePH(models.Model):
    name = models.CharField(max_length=150, unique=True)

    category = models.CharField(max_length=150, blank=True)
    address = models.TextField(blank=True)
    city = models.CharField(max_length=120, blank=True)
    province = models.CharField(max_length=120, blank=True)
    contact = models.TextField(blank=True)

    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)



    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse("ecoguide_detail", kwargs={"pk": self.pk})


class Article(models.Model):
    title = models.CharField(max_length=200, unique=True)
    slug = models.SlugField(max_length=220, unique=True)
    content = models.TextField()

    published_at = models.DateTimeField(null=True, blank=True)
    is_featured = models.BooleanField(default=False)

    category = models.ForeignKey(
        ArticleCategory,
        on_delete=models.PROTECT,
        related_name="articles",
    )

    source = models.ForeignKey(
        EcoGuidePH,
        on_delete=models.SET_NULL,
        related_name="articles",
        null=True,
        blank=True,
    )

    def __str__(self):
        return self.title


class Tip(models.Model):
    title = models.CharField(max_length=200, unique=True)
    content = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    category = models.ForeignKey(
        ArticleCategory,
        on_delete=models.PROTECT,
        related_name="tips",
    )

    source = models.ForeignKey(
        EcoGuidePH,
        on_delete=models.SET_NULL,
        related_name="tips",
        null=True,
        blank=True,
    )

    def __str__(self):
        return self.title
