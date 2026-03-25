from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=50)
    author = models.CharField(max_length=30)
    
    GENRE_CHOICES = [

        ('FICTION', 'fiction'),
        ('NON-FICTION', 'non-fiction'),
        ('THRILLER', 'thriller'),
        ('ROMANCE', 'romance'),
        ('FANTASY', 'fantasy'),
        ('SELF-HELP', 'self-help'),
        ('HISTORY', 'history'),
        ('LITERARY FICTION', 'literary-fiction'),
        ('SCI-FI', 'sci-fi'),
        ('MYSTERY', 'mystery'),
        ('HORROR', 'horror'),
        ('BIOGRAPHY', 'biography'),
        ('CRIME', 'crime'),
        ('ACTION', 'action'),
        ('BUSINESS', 'business'),
    ]

    genre = models.CharField(
        max_length=20,
        choices=GENRE_CHOICES,
        default='CRIME'
    )

    published_year = models.PositiveSmallIntegerField()