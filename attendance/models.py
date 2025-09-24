from django.db import models

ROLE_CHOICES = [
    ('participant', 'ผู้เข้าร่วมอบรม'),
    ('organizer', 'ผู้จัดอบรม'),
]

DAY_CHOICES = [
    ('day1', 'วันที่ 1 - อบรม'),
    ('day2', 'วันที่ 2 - ดูงาน'),
]

class Person(models.Model):
    first_name = models.CharField('ชื่อ', max_length=100)
    last_name = models.CharField('นามสกุล', max_length=100)
    role = models.CharField('ประเภท', max_length=20, choices=ROLE_CHOICES)
    affiliation = models.CharField('สังกัด/หน่วยงาน/คณะ', max_length=255)
    faculty_branch = models.CharField('สาขา (ถ้ามี)', max_length=255, blank=True)
    day = models.CharField('วัน', max_length=10, choices=DAY_CHOICES)
    email = models.EmailField('อีเมล', blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.affiliation})"


class Evaluation(models.Model):
    # เชื่อมกับ Person (คนที่เป็นคนประเมิน)
    evaluator = models.ForeignKey(Person, on_delete=models.CASCADE, related_name='evaluations')
    # ถ้าต้องการประเมินกิจกรรมของบุคคลอื่น ให้เพิ่ม relation target_person (optional)
    created_at = models.DateTimeField(auto_now_add=True)
    # 10 questions
    q1 = models.IntegerField(default=0)
    q2 = models.IntegerField(default=0)
    q3 = models.IntegerField(default=0)
    q4 = models.IntegerField(default=0)
    q5 = models.IntegerField(default=0)
    q6 = models.IntegerField(default=0)
    q7 = models.IntegerField(default=0)
    q8 = models.IntegerField(default=0)
    q9 = models.IntegerField(default=0)
    q10 = models.IntegerField(default=0)

    suggestion = models.TextField(blank=True)

    def avg_score(self):
        vals = [self.q1,self.q2,self.q3,self.q4,self.q5,self.q6,self.q7,self.q8,self.q9,self.q10]
        return sum(vals)/10.0
