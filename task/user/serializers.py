from rest_framework import serializers
from .models import Task
class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = '__all__'
        def get_fields(self):
            fields = super().get_fields()
            request_user = self.context['request'].user

    # creator can edit all fields
            if self.instance and request_user != self.instance.created_by:
        # assignee: only status editable
               for field_name in fields:
                   if field_name != 'status':
                       fields[field_name].read_only = True
            return fields


        