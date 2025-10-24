from django.contrib import admin
from .models import Category, Asset, Comment, Rating

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)


@admin.register(Asset)
class AssetAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'author', 'downloads', 'created_at')
    search_fields = ('title', 'description')
    list_filter = ('category', 'created_at')
    ordering = ('-created_at',)


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('asset', 'user', 'created_at')
    search_fields = ('text',)


@admin.register(Rating)
class RatingAdmin(admin.ModelAdmin):
    list_display = ('asset', 'user', 'score')
    list_filter = ('score',)
