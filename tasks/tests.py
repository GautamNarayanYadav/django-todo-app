from django.test import TestCase
from django.urls import reverse

from .models import Task


class TaskModelTests(TestCase):
    def test_create_task_defaults(self):
        task = Task.objects.create(title='Learn Django templates')
        self.assertEqual(task.priority, Task.Priority.MEDIUM)
        self.assertFalse(task.is_completed)
        self.assertEqual(str(task), 'Learn Django templates')


class TaskViewTests(TestCase):
    def setUp(self):
        self.pending = Task.objects.create(
            title='Pending task', priority=Task.Priority.HIGH
        )
        self.done = Task.objects.create(title='Done task', is_completed=True)

    def test_task_list_loads(self):
        response = self.client.get(reverse('task_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Pending task')
        self.assertContains(response, 'Done task')

    def test_create_task_via_post(self):
        response = self.client.post(
            reverse('task_create'),
            {'title': 'New task', 'priority': 'low', 'category': 'Work'},
        )
        self.assertRedirects(response, reverse('task_list'))
        self.assertTrue(Task.objects.filter(title='New task').exists())

    def test_toggle_task(self):
        self.client.post(reverse('task_toggle', args=[self.pending.pk]))
        self.pending.refresh_from_db()
        self.assertTrue(self.pending.is_completed)

        self.client.post(reverse('task_toggle', args=[self.pending.pk]))
        self.pending.refresh_from_db()
        self.assertFalse(self.pending.is_completed)

    def test_filter_completed(self):
        response = self.client.get(reverse('task_list'), {'filter': 'completed'})
        self.assertContains(response, 'Done task')
        self.assertNotContains(response, 'Pending task')

    def test_filter_high_priority(self):
        response = self.client.get(reverse('task_list'), {'filter': 'high'})
        self.assertContains(response, 'Pending task')
        self.assertNotContains(response, 'Done task')

    def test_search(self):
        response = self.client.get(reverse('task_list'), {'q': 'Pending'})
        self.assertContains(response, 'Pending task')
        self.assertNotContains(response, 'Done task')

    def test_delete_task(self):
        response = self.client.post(reverse('task_delete', args=[self.done.pk]))
        self.assertRedirects(response, reverse('task_list'))
        self.assertFalse(Task.objects.filter(pk=self.done.pk).exists())

    def test_clear_completed(self):
        self.client.post(reverse('clear_completed'))
        self.assertFalse(Task.objects.filter(is_completed=True).exists())
        self.assertTrue(Task.objects.filter(pk=self.pending.pk).exists())
