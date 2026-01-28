import random
from django.shortcuts import render, redirect
from .models import Category, Test, Question, Choice, Result


# 🏠 HOME
def home(request):
    categories = Category.objects.all()
    return render(request, 'home.html', {'categories': categories})


# 📚 Category → Testlar
def tests_by_category(request, pk):
    tests = Test.objects.filter(category_id=pk)
    return render(request, 'tests.html', {'tests': tests})


# ▶ TEST BOSHLASH
def start_test(request, pk):
    request.session.flush()  # eski sessionni tozalaydi
    request.session['answers'] = {}
    request.session['current'] = 0
    request.session['test_id'] = pk
    return redirect('question')


# ❓ SAVOLLAR (HAR SAFAR RANDOM) + VARIANTLAR RANDOM
def question_view(request):
    test_id = request.session.get('test_id')
    current = request.session.get('current', 0)

    # 🔥 Savollarni har safar random
    questions = list(
        Question.objects.filter(test_id=test_id, is_active=True).order_by('?')
    )

    if current >= len(questions):
        return redirect('result')

    question = questions[current]

    # 🔥 Variantlarni random
    choices = list(question.choice_set.all())
    random.shuffle(choices)

    if request.method == 'POST':
        selected = request.POST.get('choice')
        answers = request.session.get('answers', {})
        answers[str(question.id)] = selected
        request.session['answers'] = answers
        request.session['current'] = current + 1
        return redirect('question')

    return render(request, 'question.html', {
        'question': question,
        'choices': choices,
        'current': current + 1,
        'total': len(questions)
    })


# 📊 NATIJA
def result_view(request):
    answers = request.session.get('answers', {})
    correct = 0
    total = len(answers)
    details = []

    test_id = request.session.get('test_id')
    test = Test.objects.get(id=test_id)

    for q_id, ch_id in answers.items():
        question = Question.objects.get(id=q_id)
        selected = Choice.objects.get(id=ch_id)
        right = question.choice_set.get(is_correct=True)

        details.append({
            'question': question.text,
            'selected': selected.text,
            'correct': right.text,
            'is_correct': selected.is_correct
        })

        if selected.is_correct:
            correct += 1

    percent = int((correct / total) * 100) if total else 0

    Result.objects.create(
        test=test,
        correct=correct,
        wrong=total - correct,
        percent=percent
    )

    return render(request, 'result.html', {
        'correct': correct,
        'wrong': total - correct,
        'percent': percent,
        'details': details
    })
