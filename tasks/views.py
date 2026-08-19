from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from tasks.forms import TagForm, TaskForm
from tasks.models import Tag, Task


class TaskListView(ListView):
    model = Task
    context_object_name = "task_list"
    template_name = "tasks/task_list.html"

    def get_queryset(self):
        return super().get_queryset().prefetch_related("tags")


class TaskCreateView(CreateView):
    model = Task
    form_class = TaskForm
    template_name = "tasks/object_form.html"
    success_url = reverse_lazy("tasks:index")
    extra_context = {
        "page_title": "Create task",
        "cancel_url": reverse_lazy("tasks:index"),
    }


class TaskUpdateView(UpdateView):
    model = Task
    form_class = TaskForm
    template_name = "tasks/object_form.html"
    success_url = reverse_lazy("tasks:index")
    extra_context = {
        "page_title": "Update task",
        "cancel_url": reverse_lazy("tasks:index"),
    }


class TaskDeleteView(DeleteView):
    model = Task
    template_name = "tasks/object_confirm_delete.html"
    success_url = reverse_lazy("tasks:index")
    extra_context = {
        "page_title": "Delete task",
        "cancel_url": reverse_lazy("tasks:index"),
    }


def toggle_task_status(request: HttpRequest, pk: int) -> HttpResponse:
    task = get_object_or_404(Task, pk=pk)
    task.is_done = not task.is_done
    task.save(update_fields=("is_done",))
    return redirect("tasks:index")


class TagListView(ListView):
    model = Tag
    context_object_name = "tag_list"
    template_name = "tasks/tag_list.html"


class TagCreateView(CreateView):
    model = Tag
    form_class = TagForm
    template_name = "tasks/object_form.html"
    success_url = reverse_lazy("tasks:tag-list")
    extra_context = {
        "page_title": "Create tag",
        "cancel_url": reverse_lazy("tasks:tag-list"),
    }


class TagUpdateView(UpdateView):
    model = Tag
    form_class = TagForm
    template_name = "tasks/object_form.html"
    success_url = reverse_lazy("tasks:tag-list")
    extra_context = {
        "page_title": "Update tag",
        "cancel_url": reverse_lazy("tasks:tag-list"),
    }


class TagDeleteView(DeleteView):
    model = Tag
    template_name = "tasks/object_confirm_delete.html"
    success_url = reverse_lazy("tasks:tag-list")
    extra_context = {
        "page_title": "Delete tag",
        "cancel_url": reverse_lazy("tasks:tag-list"),
    }
