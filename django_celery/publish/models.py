from django.db import models
from django.utils import timezone
from django.contrib.auth import get_user_model
from django.urls import reverse

User = get_user_model()

class Post(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    created = models.DateTimeField(verbose_name="Created date", default=timezone.now())
    title = models.CharField(verbose_name='Title', max_length=200)
    content = models.TextField(verbose_name='Content')
    slug = models.SlugField('Slug')
    view_count = models.IntegerField("View Count", default=0)

    def get_absolute_url(self):
        return reverse("view_post", args=[self.slug])

    def __str__(self):
        return "'%s' by %s" % (self.title, self.author)

