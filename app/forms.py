from django import forms


class FontTimesForm(forms.Form):
    text = forms.CharField(label="Text")
    n = forms.IntegerField(
        label="Number of repetitions",
        min_value=0,
    )


class NoTeenSumForm(forms.Form):
    a = forms.IntegerField(label="First number")
    b = forms.IntegerField(label="Second number")
    c = forms.IntegerField(label="Third number")


class XyzThereForm(forms.Form):
    text = forms.CharField(label="Text")


class CenteredAverageForm(forms.Form):
    nums = forms.CharField(
        label="Numbers separated by commas",
        help_text="Example: 1, 2, 3, 4, 100",
    )

    def clean_nums(self):
        nums_text = self.cleaned_data["nums"]

        try:
            nums = [
                int(number.strip())
                for number in nums_text.split(",")
            ]
        except ValueError:
            raise forms.ValidationError(
                "Enter integers separated by commas."
            )

        if len(nums) < 3:
            raise forms.ValidationError(
                "Enter at least three numbers."
            )

        return nums
