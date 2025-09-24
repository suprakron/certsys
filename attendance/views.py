from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from django.http import HttpResponse
from .forms import EvaluationForm, RegistrationForm
from .models import Person, Evaluation
from .utils_cert import render_certificate_to_pdf
from django.views.decorators.csrf import csrf_exempt
import os


def register_view(request):
    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            person = form.save()
            return redirect("attendance:thanks", person_id=person.id)
    else:
        form = RegistrationForm()
    return render(request, "attendance/register.html", {"form": form})



def evaluate_view(request, person_id):
    person = get_object_or_404(Person, id=person_id)
    if request.method == "POST":
        eform = EvaluationForm(request.POST)
        if eform.is_valid():
            eval_obj = eform.save(commit=False)
            eval_obj.evaluator = person
            eval_obj.save()
            return redirect("attendance:thanks", person_id=person.id)
    else:
        eform = EvaluationForm()
    return render(
        request, "attendance/evaluate.html", {"form": eform, "person": person}
    )


def thanks_view(request, person_id):
    person = get_object_or_404(Person, id=person_id)
    return render(request, "attendance/thanks.html", {"person": person})


def download_certificate(request, person_id):
    person = get_object_or_404(Person, id=person_id)
    pdf_bytes = render_certificate_to_pdf(
        name_text=f"{person.first_name} {person.last_name}",
        affiliation_text=person.affiliation,
        day_label=dict(Person._meta.get_field("day").choices).get(person.day, ""),
        template_file="format1.png",
    )

    resp = HttpResponse(pdf_bytes.getvalue(), content_type="application/pdf")
    resp["Content-Disposition"] = (
        f'attachment; filename="certificate_{person.first_name}_{person.last_name}.pdf"'
    )
    return resp


def view_certificate(request, person_id):
    person = get_object_or_404(Person, id=person_id)
    pdf_bytes = render_certificate_to_pdf(
        name_text=f"{person.first_name} {person.last_name}",
        affiliation_text=person.affiliation,
        day_label="วันที่ 24 กันยายน 2565",
    )
    resp = HttpResponse(pdf_bytes.getvalue(), content_type="application/pdf")
    resp["Content-Disposition"] = (
        f'inline; filename="certificate_{person.first_name}_{person.last_name}.pdf"'
    )
    return resp
