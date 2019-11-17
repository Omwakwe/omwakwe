from django.shortcuts import render
from django.views import View


class Home(View):
    template_name = "home/home.html"

    def dispatch(self, *args, **kwargs):
        return super(Home, self).dispatch(*args, **kwargs)

    def get(self, request, *args, **kwargs):
        return render(request, self.template_name, {})