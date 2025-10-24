from django.db import models
from django.contrib.auth.models import User


class Game(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)

    class Meta:
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name


class Asset(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='assets')
    game = models.ForeignKey(Game, on_delete=models.CASCADE, related_name='assets', null=True, blank=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='user_assets')
    downloads = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    cover_image = models.ImageField(upload_to='covers/', null=True, blank=True)

    #Nuevo campo: archivo descargable
    file = models.FileField(upload_to='assets/files/', null=True, blank=True)

    def __str__(self):
        return self.title

    #Calificación promedio
    def average_rating(self):
        ratings = self.ratings.all()
        if ratings.exists():
            return round(sum(r.score for r in ratings) / ratings.count(), 1)
        return "Sin calificar"

    #Contador de descargas
    def increase_downloads(self):
        """Incrementa el contador de descargas."""
        self.downloads += 1
        self.save(update_fields=['downloads'])


class Comment(models.Model):
    asset = models.ForeignKey(Asset, on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='user_comments')
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Comentario de {self.user.username} en {self.asset.title}"


class Rating(models.Model):
    asset = models.ForeignKey(Asset, on_delete=models.CASCADE, related_name='ratings')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='user_ratings')
    score = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.user.username} - {self.asset.title}: {self.score}"
