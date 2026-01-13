from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from blog_app.models import Post

class BlogTests(TestCase):

    def setUp(self):
        self.client = Client()
        # Create user with username matching the email since views.py uses email for authentication
        self.user = User.objects.create_user(username='test@test.com', email='test@test.com', password='password')

    def test_home_page(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'home.html')
        self.assertContains(response, "Blog Post 1")

    def test_about_page(self):
        response = self.client.get(reverse('about'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'about.html')
        self.assertContains(response, "About")

    def test_register_page(self):
        response = self.client.get(reverse('register'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'register.html')

    def test_login_page(self):
        response = self.client.get(reverse('login'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'login.html')

    def test_registration(self):
        response = self.client.post(reverse('register'), {
            'username': 'newuser',
            'email': 'new@test.com',
            'password1': 'ComplexPass123!',
            'password2': 'ComplexPass123!'
        })
        if response.status_code != 302:
            print(response.context['form'].errors)
        self.assertEqual(response.status_code, 302)  # Redirect to home
        self.assertTrue(User.objects.filter(username='newuser').exists())

    def test_login_success(self):
        response = self.client.post(reverse('login'), {
            'email': 'test@test.com',
            'password': 'password'
        })
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, reverse('home'))

    def test_logout(self):
        self.client.login(username='test@test.com', password='password')
        response = self.client.get(reverse('logout'))
        self.assertEqual(response.status_code, 302)
