from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import generics,status
from main.serializer.tasks import TaskCreateSerializer
from ..models.tasks import Task

class TaskCreateView(generics.CreateAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskCreateSerializer
    permission_classes = [IsAuthenticated]

    def get_serializer_context(self):
        context = super().get_serializer_context()
        context['request'] = self.request
        return context

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            task = serializer.save()
        except Exception as e:
            print(f"ERROR during saving task: {e}")
            raise

        # Return the saved task with success message
        response_serializer = self.get_serializer(task)

        return Response({
            "success": True,
            "data": response_serializer.data
        }, status=status.HTTP_201_CREATED)