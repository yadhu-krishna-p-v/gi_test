from rest_framework.test import APITestCase
from django.urls import reverse
from rest_framework import status
from django.core.files.uploadedfile import SimpleUploadedFile


class CSVUploadAPITest(APITestCase):

    def setUp(self):
        self.url = reverse('upload-csv')  # your URL name

    def test_upload_valid_csv(self):
        csv_content = b"name,email\nJohn Doe,john@example.com"

        file = SimpleUploadedFile(
            "test.csv",
            csv_content,
            content_type="text/csv"
        )

        response = self.client.post(self.url, {'file': file}, format='multipart')

        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_upload_invalid_csv(self):
        csv_content = b"name,email\n,invalid-email"

        file = SimpleUploadedFile(
            "test.csv",
            csv_content,
            content_type="text/csv"
        )

        response = self.client.post(self.url, {'file': file}, format='multipart')

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)