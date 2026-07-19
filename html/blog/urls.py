from django.urls import path, re_path
from . import views

urlpatterns = [
    path('', views.home, name='blog_home'),
    path('about/', views.about, name='blog_about'),
    # Dynamic integer parameter
    path('post/<int:post_id>/', views.post_detail, name='blog_post_detail'),
    # Dynamic string parameter
    path('author/<str:author_name>/', views.author_detail, name='blog_author_detail'),
    # Regex path example (e.g., 4 digit year)
    re_path(r'^archive/(?P<year>[0-9]{4})/$', views.archive_year, name='blog_archive_year'),
    # Kwargs example with multiple params
    path('info/<str:section>/<str:category>/<int:item_id>/', views.info_section, {'extra': 'Extra Info'}, name='blog_info_section'),
    path('filters-demo/', views.blog_template_filters_demo, name='blog_template_filters_demo'),
    path('control-flow-examples/', views.control_flow_examples, name='blog_control_flow_examples'),
]
