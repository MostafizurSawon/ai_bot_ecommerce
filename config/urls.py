
from django.contrib import admin
from django.urls import path, include
from myapp.views import chat_demo

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', chat_demo),  # চাইলে হোমেই খুলবে
    path('chat/', include('myapp.urls')),  # যদি আগে থেকে থাকে
]

# cd /path/to/project_unpack
# python3 -m venv .venv
# source .venv/bin/activate
# python -V


# python manage.py import_docs docs.csv demo
# python manage.py reindex_bot demo