from django.contrib import admin
from django.contrib import admin
from .models import Post

admin.site.register(Post)

# Register your models here.
from django.contrib import admin
from .models import Post  # <-- this line imports Post

admin.site.register(Post)
from django.contrib import admin
from .models import Post

admin.site.register(Post)
from django.contrib import admin
from .models import Post

# Avoid registering Post twice
if not admin.site.is_registered(Post):
    admin.site.register(Post)
from django.contrib import admin
from .models import Post

admin.site.register(Post)  # <-- Only one line registering Post
from django.contrib import admin
from .models import Post

admin.site.register(Post)
admin.site.register(Post)  # <-- this second line, or duplicate import, is causing the crash
from django.contrib import admin
from .models import Post

admin.site.register(Post)  # only ONE registration
