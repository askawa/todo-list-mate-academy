from django import forms

from tasks.models import Tag, Task


class DateTimeLocalInput(forms.DateTimeInput):
    input_type = "datetime-local"


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ("content", "deadline", "is_done", "tags")
        widgets = {
            "deadline": DateTimeLocalInput(format="%Y-%m-%dT%H:%M"),
            "tags": forms.CheckboxSelectMultiple,
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["deadline"].input_formats = ["%Y-%m-%dT%H:%M"]
        self.fields["content"].widget.attrs["class"] = "form-control"
        self.fields["deadline"].widget.attrs["class"] = "form-control"
        self.fields["is_done"].widget.attrs["class"] = "form-check-input"


class TagForm(forms.ModelForm):
    class Meta:
        model = Tag
        fields = ("name",)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["name"].widget.attrs["class"] = "form-control"
