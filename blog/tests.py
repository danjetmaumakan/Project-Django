from django.test import TestCase

from django.contrib.auth import get_user_model
from django.urls import reverse
from .models import Post


class PostTests(TestCase):
    def test_model_and_admin(self):
        user = get_user_model().objects.create_superuser('testadmin', password=None)
        post = Post.objects.create(author=user, title='Uji Post', text='Isi')
        self.assertIsNone(post.published_date)
        self.assertEqual(str(post), 'Uji Post')
        post.publish()
        post.refresh_from_db()
        self.assertIsNotNone(post.published_date)
        url = reverse('admin:blog_post_add')
        self.assertEqual(self.client.get(url).status_code, 302)
        self.client.force_login(user)
        self.assertEqual(self.client.get(url).status_code, 200)
        response = self.client.post(url, {
            'author': user.pk, 'title': 'Uji admin', 'text': 'Isi',
            'created_date_0': '2026-01-01', 'created_date_1': '10:00:00', '_save': 'Save',
        })
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Post.objects.filter(title='Uji admin').exists())
        user.delete()
        self.assertFalse(Post.objects.exists())
