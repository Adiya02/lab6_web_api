from django.db import models

class Group(models.Model):
    name = models.CharField(max_length=100, verbose_name="Название группы")
    age_range = models.CharField(max_length=50, verbose_name="Возрастная группа")

    def __str__(self):
        return self.name

class Child(models.Model):
    first_name = models.CharField(max_length=100, verbose_name="Имя")
    last_name = models.CharField(max_length=100, verbose_name="Фамилия")
    birth_date = models.DateField(verbose_name="Дата рождения")
    group = models.ForeignKey(Group, on_delete=models.CASCADE, related_name='children', verbose_name="Группа")

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class Teacher(models.Model):
    first_name = models.CharField(max_length=100, verbose_name="Имя")
    last_name = models.CharField(max_length=100, verbose_name="Фамилия")
    groups = models.ManyToManyField(Group, related_name='teachers', verbose_name="Группы")

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
