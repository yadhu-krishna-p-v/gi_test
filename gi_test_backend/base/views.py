import csv
import io
from django.shortcuts import render
from .serilaizers import CsvuploadSerializer
from rest_framework.views import APIView
from rest_framework.response import Response

# Create your views here.
class CsvUploadView(APIView):
    def post(self, request):
        file = request.FILES.get('file')
        if not file:
            return Response({'error': 'No file uploaded'}, status=400)
        if not file.name.endswith('.csv'):
            return Response({"error": "Only .csv files are allowed."}, status=400)
        total_success = 0
        total_failed = 0
        errors = []
        data_set = file.read().decode('UTF-8')
        io_string = io.StringIO(data_set)
        reader = csv.DictReader(io_string)
        for index, data in enumerate(reader, start=1):
            email = data.get('email')
            name = data.get('name')
            if not email:
                total_failed += 1
                errors.append({
                    "row": index,
                    "error": "Email is Missing"
                })
                continue
            if not name:
                total_failed += 1
                errors.append({
                    "row": index,
                    "error": "Name is Missing"
                })
                continue
            serializer = CsvuploadSerializer(data=data)
            print(data)
            if serializer.is_valid():
                serializer.save()
                total_success += 1
            else:
                total_failed += 1
                errors.append({
                    "row": index,
                    "error": serializer.errors
                })
        return Response(
            {
                "Total Success": total_success,
                "Total Failed": total_failed,
                "error detail": errors
            }, status=200
        )
        