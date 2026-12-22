from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import BlogPost


class PostPermissionsTests(TestCase):
    def test_write_edit_and_read_as_different_users(self):
        users = get_user_model().objects
        author = users.create_user(username="author")
        reader = users.create_user(username="reader")
        new_url = reverse("new")
        self.assertRedirects(self.client.get(new_url), "/accounts/login/?next=/posts/new/")
        self.client.force_login(author)
        self.assertRedirects(self.client.post(new_url, {"title": "初稿", "text": "正文"}), "/")
        post = BlogPost.objects.get(owner=author)
        edit_url = reverse("edit", args=[post.pk])
        self.assertRedirects(self.client.post(edit_url, {"title": "定稿", "text": "更新后的正文"}), "/")
        self.client.force_login(reader)
        self.assertEqual(self.client.get(edit_url).status_code, 404)
        self.assertEqual(self.client.post(edit_url, {"title": "修改", "text": "其他用户"}).status_code, 404)
        self.client.logout()
        response = self.client.get("/")
        self.assertContains(response, "定稿")
        self.assertContains(response, "更新后的正文")
        self.assertNotContains(response, edit_url)
