
from rest_framework import serializers
from ..models.tasks import Task,TaskStatusHistory,TaskStatus

class TaskCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = ['title', 'description', 'priority', 'entity', 'current_handler', 'expected_finish']

    def create(self, validated_data):
        request = self.context.get('request')
        user = request.user if request else None
        validated_data['created_by'] = user

        # Create the Task instance
        task = super().create(validated_data)

        # Optionally create initial status history
        TaskStatusHistory.objects.create(
            task=task,
            status=TaskStatus.NEW,
            changed_by=user,
            color=None
        )

        # Set task.current_status to the newly created TaskStatusHistory and save
        task.current_status = task.status_history.last()
        task.save(update_fields=['current_status'])

        return task