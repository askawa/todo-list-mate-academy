from datetime import timedelta

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from tasks.models import Tag, Task


class TodoListTests(TestCase):
    def test_task_default_ordering(self):
        done = Task.objects.create(content="Done", is_done=True)
        old = Task.objects.create(content="Old")
        Task.objects.filter(pk=old.pk).update(
            datetime=timezone.now() - timedelta(days=1)
        )
        newest = Task.objects.create(content="Newest")

        self.assertEqual(list(Task.objects.all()), [newest, old, done])

    def test_home_displays_task_information_and_tags(self):
        tag = Tag.objects.create(name="work")
        task = Task.objects.create(
            content="Complete project",
            deadline=timezone.now() + timedelta(days=1),
        )
        task.tags.add(tag)

        response = self.client.get(reverse("tasks:index"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Complete project")
        self.assertContains(response, "work")
        self.assertContains(response, "Not done")

    def test_toggle_changes_status_and_redirects_home(self):
        task = Task.objects.create(content="Toggle me")

        response = self.client.post(
            reverse("tasks:task-toggle-status", args=[task.pk])
        )

        task.refresh_from_db()
        self.assertTrue(task.is_done)
        self.assertRedirects(response, reverse("tasks:index"))

    def test_tag_list_is_available(self):
        Tag.objects.create(name="home")

        response = self.client.get(reverse("tasks:tag-list"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "home")

    def test_task_crud(self):
        tag = Tag.objects.create(name="study")
        response = self.client.post(
            reverse("tasks:task-create"),
            {
                "content": "Read Django docs",
                "deadline": "2030-01-02T12:30",
                "tags": [tag.pk],
            },
        )
        task = Task.objects.get()
        self.assertRedirects(response, reverse("tasks:index"))
        self.assertEqual(list(task.tags.all()), [tag])

        response = self.client.post(
            reverse("tasks:task-update", args=[task.pk]),
            {"content": "Build Django app", "tags": [tag.pk]},
        )
        task.refresh_from_db()
        self.assertRedirects(response, reverse("tasks:index"))
        self.assertEqual(task.content, "Build Django app")

        response = self.client.post(
            reverse("tasks:task-delete", args=[task.pk])
        )
        self.assertRedirects(response, reverse("tasks:index"))
        self.assertFalse(Task.objects.exists())

    def test_tag_crud(self):
        response = self.client.post(
            reverse("tasks:tag-create"), {"name": "personal"}
        )
        tag = Tag.objects.get()
        self.assertRedirects(response, reverse("tasks:tag-list"))

        response = self.client.post(
            reverse("tasks:tag-update", args=[tag.pk]),
            {"name": "home"},
        )
        tag.refresh_from_db()
        self.assertRedirects(response, reverse("tasks:tag-list"))
        self.assertEqual(tag.name, "home")

        response = self.client.post(
            reverse("tasks:tag-delete", args=[tag.pk])
        )
        self.assertRedirects(response, reverse("tasks:tag-list"))
        self.assertFalse(Tag.objects.exists())
