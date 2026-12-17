from django.test import SimpleTestCase


class PageTest(SimpleTestCase):
    def test_index(self):
        response = self.client.get("/")
        self.assertTemplateUsed(response, "index.html")
        self.assertContains(response, "Example Domain")
        self.assertContains(response, "https://iana.org/help/example-domains")
