from django import forms
from .models import Score


class scoreForm(forms.ModelForm):
    # control room/class
    class Meta:
        model = Score
        fields = ["dance_challenges", "what_learned", "comments"]
        # Many of the attributes in the Meta class are in common with CBVs because the CBV was using them behind the scenes to create a ModelForm as previously mentioned.
        widgets = {
            "date": forms.DateInput(
                format=("%Y-%m-%d"),
                attrs={"placeholder": "write the challlenges faced you", "what you learn from this level ": "your comments"},
            ),
        }