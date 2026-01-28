from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name


class Test(models.Model):
    title = models.CharField(max_length=200)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.category.name} - {self.title}"


class Question(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)  # 🔥 YANGI
    test = models.ForeignKey(Test, on_delete=models.CASCADE)
    text = models.TextField()
    image = models.ImageField(upload_to='questions/', blank=True, null=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.text[:50]


class Choice(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    text = models.CharField(max_length=300, blank=True)
    image = models.ImageField(upload_to='choices/', blank=True, null=True)
    is_correct = models.BooleanField(default=False)

    def __str__(self):
        return self.text if self.text else "Image choice"

class Result(models.Model):
    test = models.ForeignKey(Test, on_delete=models.CASCADE)
    correct = models.IntegerField()
    wrong = models.IntegerField()
    percent = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.test.title} - {self.percent}%"
