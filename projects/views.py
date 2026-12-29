from rest_framework.viewsets import ModelViewSet
from .serializers import ProjectSerializer
from .models import Project

# Create your views here.
class ProjectViewSet(ModelViewSet):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer

    def perform_create(self, serializer):
        serializer.save(owner = self.request.user)