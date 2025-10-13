from django.shortcuts import render, get_object_or_404, redirect
from .models import Question, Choice  # noqa: F401


def index(request):
    questions = Question.objects.order_by("-pub_date")[:5]
    return render(request, "polls/index.html", {"questions": questions})


def detail(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    return render(request, "polls/detail.html", {"question": question})


def vote(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    choice_id = request.POST.get("choice")

    if choice_id:
        choice = question.choice_set.get(pk=choice_id)
        choice.votes += 1
        choice.save()

    return redirect("results", question_id=question.id)


def results(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    return render(request, "polls/results.html", {"question": question})
