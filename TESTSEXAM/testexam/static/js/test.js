let current = 0;
let questions;
let progressBar;

document.addEventListener("DOMContentLoaded", function () {
    questions = document.querySelectorAll(".question-card");
    progressBar = document.getElementById("progressBar");
    showQuestion(0);
});

function showQuestion(index) {
    questions.forEach(q => q.classList.remove("active"));
    questions[index].classList.add("active");

    let percent = ((index + 1) / questions.length) * 100;
    progressBar.style.width = percent + "%";
}

function nextQuestion() {
    let radios = questions[current].querySelectorAll("input[type=radio]");
    let checked = false;

    radios.forEach(r => {
        if (r.checked) checked = true;
    });

    if (!checked) {
        alert("Variant tanlang!");
        return;
    }

    current++;

    if (current < questions.length) {
        showQuestion(current);
    } else {
        document.getElementById("testForm").submit();
    }
}
