from django.shortcuts import render

from .forms import (
    FontTimesForm,
    NoTeenSumForm,
    XyzThereForm,
    CenteredAverageForm,
)


def font_times(text, n):
    return text * n


def fix_teen(number):
    if 13 <= number <= 19 and number not in (15, 16):
        return 0

    return number


def no_teen_sum(a, b, c):
    return fix_teen(a) + fix_teen(b) + fix_teen(c)


def xyz_there(text):
    for index in range(len(text) - 2):
        if text[index:index + 3] == "xyz":
            if index == 0 or text[index - 1] != ".":
                return True

    return False


def centered_average(nums):
    nums = sorted(nums)

    centered_nums = nums[1:-1]

    return int(sum(centered_nums) / len(centered_nums))


# Django views


def home(request):
    return render(request, "app/home.html")


def font_times_view(request):
    result = None

    if request.method == "POST":
        form = FontTimesForm(request.POST)

        if form.is_valid():
            text = form.cleaned_data["text"]
            n = form.cleaned_data["n"]

            result = font_times(text, n)
    else:
        form = FontTimesForm()

    return render(request, "app/challenge.html", {
        "form": form,
        "title": "Font Times",
        "result": result,
    })


def no_teen_sum_view(request):
    result = None

    if request.method == "POST":
        form = NoTeenSumForm(request.POST)

        if form.is_valid():
            a = form.cleaned_data["a"]
            b = form.cleaned_data["b"]
            c = form.cleaned_data["c"]

            result = no_teen_sum(a, b, c)
    else:
        form = NoTeenSumForm()

    return render(request, "app/challenge.html", {
        "form": form,
        "title": "No Teen Sum",
        "result": result,
    })


def xyz_there_view(request):
    result = None

    if request.method == "POST":
        form = XyzThereForm(request.POST)

        if form.is_valid():
            text = form.cleaned_data["text"]

            result = xyz_there(text)
    else:
        form = XyzThereForm()

    return render(request, "app/challenge.html", {
        "form": form,
        "title": "XYZ There",
        "result": result,
    })


def centered_average_view(request):
    result = None

    if request.method == "POST":
        form = CenteredAverageForm(request.POST)

        if form.is_valid():
            nums = form.cleaned_data["nums"]

            result = centered_average(nums)
    else:
        form = CenteredAverageForm()

    return render(request, "app/challenge.html", {
        "form": form,
        "title": "Centered Average",
        "result": result,
    })
