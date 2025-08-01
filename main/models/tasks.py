from django.db import models
from django.core.exceptions import ValidationError
# Create your models here.

    

class Priority(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=50, unique=True)
    color = models.CharField(max_length=20)  # For example: "#FF0000"

    def __str__(self):
        return self.name

class TaskStatus(models.TextChoices):
    NEW = "new", "New"
    IN_PROGRESS = "in_progress", "In Progress"
    PENDING = "pending", "Pending"
    COMPLETED = "completed", "Completed"
    REJECTED = "rejected", "Rejected"

class Task(models.Model):
    id = models.AutoField(primary_key=True)
    created_by = models.ForeignKey("User", on_delete=models.CASCADE, related_name="created_tasks")
    entity = models.ForeignKey("Entity", on_delete=models.CASCADE, related_name="tasks")
    title = models.CharField(max_length=255)
    description = models.TextField()
    priority = models.ForeignKey("Priority", on_delete=models.SET_NULL, null=True, blank=True)
    current_status = models.ForeignKey("TaskStatusHistory", on_delete=models.SET_NULL, null=True, blank=True, related_name="current_tasks")
    current_handler = models.ForeignKey("User", on_delete=models.SET_NULL, null=True, blank=True, related_name="assigned_tasks")
    created_at = models.DateTimeField(auto_now_add=True)
    expected_finish = models.DateField(null=True, blank=True) 

    def __str__(self):
        return self.title

class TaskStatusHistory(models.Model):
    id = models.AutoField(primary_key=True)
    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name="status_history")
    status = models.CharField(max_length=20, choices=TaskStatus.choices)
    color = models.CharField(max_length=20, blank=True, null=True)
    changed_by = models.ForeignKey("User", on_delete=models.SET_NULL, null=True)
    changed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.task.title} → {self.status}"

class ItemStatus(models.TextChoices):
    PENDING = "pending", "Pending"
    APPROVED = "approved", "Approved"
    DELIVERED = "delivered", "Delivered"
    REJECTED = "rejected", "Rejected"

class Unit(models.TextChoices):
    PCS = "pcs", "Pieces"
    KG = "kg", "Kilograms"
    METER = "meter", "Meters"
    LITER = "liter", "Liters"
    BOX = "box", "Box"
    PACK = "pack", "Pack"
    
class TaskRequiredItem(models.Model):
    id = models.AutoField(primary_key=True)
    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name="required_items")
    name = models.CharField(max_length=255)
    quantity = models.PositiveIntegerField(default=1)
    
    unit = models.CharField(
        max_length=20,
        choices=Unit.choices,
        default=Unit.PCS,
        blank=True,
        null=True,
    )

    status = models.CharField(
        max_length=20,
        choices=ItemStatus.choices,
        default=ItemStatus.PENDING
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} ({self.quantity} {self.unit or ''}) - {self.status}"
    
class TaskFileType(models.TextChoices):
    IMAGE = "image", "Image"
    VIDEO = "video", "Video"
    PDF = "pdf", "PDF"
    DOCUMENT = "document", "Document"
    OTHER = "other", "Other"

class TaskFile(models.Model):
    id = models.AutoField(primary_key=True)
    file = models.FileField(upload_to="task_files/")
    file_type = models.CharField(
        max_length=20,
        choices=TaskFileType.choices,
        default=TaskFileType.OTHER
    )

    task = models.ForeignKey("Task", on_delete=models.CASCADE, null=True, blank=True, related_name="files")
    required_item = models.ForeignKey("TaskRequiredItem", on_delete=models.CASCADE, null=True, blank=True, related_name="files")

    uploaded_by = models.ForeignKey("User", on_delete=models.SET_NULL, null=True, blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def clean(self):
        # Ensure that exactly one of task or required_item is set
        if bool(self.task) == bool(self.required_item):
            raise ValidationError("Exactly one of 'task' or 'required_item' must be set, but not both or neither.")

    def save(self, *args, **kwargs):
        self.clean()  # Validate before saving
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.file_type.capitalize()} File #{self.id}"