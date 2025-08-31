from django.contrib import admin

from .models import Url, Visit


class VisitInline(admin.TabularInline):
    model= Visit
    extra= 0

@admin.register(Url)
class UrlAdmin(admin.ModelAdmin):
    list_display = ("shortId", "redirectURL")
    search_fields = ("shortId", "redirectURL")
    inlines=[VisitInline]

@admin.register(Visit)
class VisitAdmin(admin.ModelAdmin):
    list_display = ("short_url", "visitedHistory")
    list_filter = ("visitedHistory",)