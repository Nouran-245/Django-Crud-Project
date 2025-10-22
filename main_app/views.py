from django.shortcuts import render, redirect ,get_object_or_404
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.views.generic import ListView
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Level, Score
from django.urls import reverse
from django.contrib import messages
from django.contrib.auth.models import User


class LevelCreate(LoginRequiredMixin, CreateView):
    model = Level
    fields = ["name", "status", "description"]
    template_name = "score_form.html"

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


class LevelList(LoginRequiredMixin, ListView):
    model = Level
    template_name = "home.html"


class ScoreCreate(LoginRequiredMixin, CreateView):
    model = Score
    fields = ["dance_challenges", "what_learned", "comments"]
    template_name = "score_form.html"

    def form_valid(self, form):
        form.instance.user = self.request.user
        level_id = self.kwargs.get("level_id")
        form.instance.level = Level.objects.get(pk=level_id)
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['level'] = Level.objects.get(pk=self.kwargs['level_id'])
        return context

    def get_success_url(self):
        return reverse("score-list")
    model = Score
    fields = ["dance_challenges", "what_learned", "comments"]
    template_name = "score_form.html"

    def form_valid(self, form):
        form.instance.user = self.request.user
        level_id = self.kwargs.get("level_id")
        form.instance.level_id = level_id
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['level'] = Level.objects.get(pk=self.kwargs['level_id'])
        return context

    def get_success_url(self):
        return "/score/"


class ScoreList(LoginRequiredMixin, ListView):
    model = Score
    template_name = "score.html"

    def get_queryset(self):
        return Score.objects.filter(user=self.request.user)


class ScoreUpdate(LoginRequiredMixin, UpdateView):
    model = Score
    fields = ["dance_challenges", "what_learned", "comments"]
    template_name = "score_form.html"

    def get_success_url(self):
        return "/score/"


class ScoreDelete(LoginRequiredMixin, DeleteView):
    model = Score
    template_name = "confirm_delete.html"
    success_url = "/score/"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['score'] = self.object
        return context



def base(request):
    return render(request, "base.html")


@login_required
def home(request):
    levels = Level.objects.all()
    return render(request, "home.html", {"levels": levels})


@login_required
def info(request):
    return render(request, "info.html")


@login_required
def question(request, level_id):
    level = get_object_or_404(Level, pk=level_id)
    message = ""

    if request.method == "POST":
        user_answer = request.POST.get("answer", "").strip()
        if user_answer.lower() == level.correct_answer.lower():
            
            level.status = "Finished"
            level.save()
            
            return redirect("score-create", level_id=level.level_id)
        else:
            message = "Wrong! Try again."

    return render(request, "question.html", {
        "level": level,
        "question_text": level.question_text,
        "message": message
    })


def signup(request):
    error_message = ""
    
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, "Account created! Please sign in.")
            return redirect("signin")
        else:
            error_message = "Invalid sign up - please check your inputs."
    else:
        form = UserCreationForm()
    
    context = {
        "form": form,
        "error_message": error_message
    }
    return render(request, "signup.html", context)


def signin(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect("home")
        else:
            messages.error(request, "Invalid username or password. Try again.")
    else:
        form = AuthenticationForm()

    return render(request, "signin.html", {"form": form})


@login_required
def signout(request):
    logout(request)
    return redirect('signin')
