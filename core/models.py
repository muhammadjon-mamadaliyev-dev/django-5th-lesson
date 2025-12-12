from django.db import models

# Create your models here.

from django.db import models
from django.contrib.auth import get_user_model

Foydalanuvchi = get_user_model()


class Test(models.Model):
    nomi = models.CharField(max_length=255)
    yaratuvchi = models.ForeignKey(Foydalanuvchi, on_delete=models.CASCADE)
    yaratilgan_vaqt = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.nomi


class Savol(models.Model):
    matn = models.TextField()
    test = models.ForeignKey(Test, related_name="savollar", on_delete=models.CASCADE)


class Javob(models.Model):
    matn = models.CharField(max_length=255)
    togri = models.BooleanField(default=False)
    savol = models.ForeignKey(Savol, related_name="variantlar", on_delete=models.CASCADE)


class YuborilganTest(models.Model):
    test = models.ForeignKey(Test, on_delete=models.CASCADE)
    foydalanuvchi = models.ForeignKey(Foydalanuvchi, on_delete=models.CASCADE)
    togri_soni = models.IntegerField(default=0)
    yuborilgan_vaqt = models.DateField(auto_now_add=True)


class TanlanganJavob(models.Model):
    savol = models.ForeignKey(Savol, on_delete=models.CASCADE)
    javob = models.ForeignKey(Javob, on_delete=models.CASCADE)
    natija = models.ForeignKey(YuborilganTest, related_name="tanlanganlar", on_delete=models.CASCADE)
    togri = models.BooleanField(default=False)
    vaqt = models.DateField(auto_now_add=True)