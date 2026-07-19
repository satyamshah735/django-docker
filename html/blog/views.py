
from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    return render(request, "blog_home.html")

def about(request):
    return render(request, "blog_about.html")

# Dynamic integer parameter example
def post_detail(request, post_id):
    return render(request, "blog_post_detail.html", {"post_id": post_id})

# Dynamic string parameter example
def author_detail(request, author_name):
    return render(request, "blog_author_detail.html", {"author_name": author_name})

# Regex path example
def archive_year(request, year):
    return render(request, "blog_archive_year.html", {"year": year})

# Kwargs example with multiple params
def info_section(request, section, category, item_id, extra=None):
    return render(request, "blog_info_section.html", {
        "section": section,
        "category": category,
        "item_id": item_id,
        "extra": extra
    })
def blog_template_filters_demo(request):
    import datetime
    context = {
        'text': 'hello world',
        'long_text': 'This is a long sentence with many words.',
        'multiline_text': 'Line1\nLine2',
        'number': 5,
        'number2': 10,
        'mylist': ['a', 'b', 'c', 'd'],
        'yes_value': True,
        'plural_count': 2,
        'current_time': datetime.datetime(2026, 5, 4, 12, 34, 56),
        'since_time': datetime.datetime(2020, 1, 1, 0, 0, 0),
        'until_time': datetime.datetime(2030, 1, 1, 0, 0, 0),
        'float_number': 3.14159,
    }
    return render(request, 'blog_template_filters_demo.html', context)

# Control flow examples view
from datetime import datetime
def control_flow_examples(request):
    context = {
        'user': 'Satyam',
        'items': ['Apple', 'Banana', 'Cherry'],
        'empty_list': [],
        'color_rows': ['red', 'green', 'blue'],
        'var1': '',
        'var2': None,
        'var3': 'First non-empty!',
        'current_time': datetime.now(),
        'unsafe_html': '<b>This is bold HTML</b>',
        'section': 'examples',
        'category': 'control-flow',
        'item_id': 101,
    }
    return render(request, 'blog_control_flow_examples.html', context)
