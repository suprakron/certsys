from django import forms
from .models import Person, Evaluation

class RegistrationForm(forms.ModelForm):
    class Meta:
        model = Person
        fields = ['first_name', 'last_name', 'role', 'affiliation', 'faculty_branch', 'day', 'email']
        labels = {
            'first_name': 'ชื่อ',
            'last_name': 'นามสกุล',
            'role': 'ประเภท',
            'affiliation': 'สังกัด/หน่วยงาน/คณะ',
            'faculty_branch': 'สาขา (ถ้ามี)',
            'day': 'วัน',
            'email': 'อีเมล',
        }

class EvaluationForm(forms.ModelForm):
    class Meta:
        model = Evaluation
        fields = ['q1','q2','q3','q4','q5','q6','q7','q8','q9','q10','suggestion']
        labels = {
            'q1': '1. ความพึงพอใจหัวข้อ 1',
            'q2': '2. ความพึงพอใจหัวข้อ 2',
            'q3': '3. ความพึงพอใจหัวข้อ 3',
            'q4': '4. ความพึงพอใจหัวข้อ 4',
            'q5': '5. ความพึงพอใจหัวข้อ 5',
            'q6': '6. ความพึงพอใจหัวข้อ 6',
            'q7': '7. ความพึงพอใจหัวข้อ 7',
            'q8': '8. ความพึงพอใจหัวข้อ 8',
            'q9': '9. ความพึงพอใจหัวข้อ 9',
            'q10': '10. ความพึงพอใจหัวข้อ 10',
            'suggestion': 'ข้อเสนอแนะเพิ่มเติม',
        }
        widgets = {
            'suggestion': forms.Textarea(attrs={'rows':4}),
        }
