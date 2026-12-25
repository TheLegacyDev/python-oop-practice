"""
ПРАКТИЧЕСКАЯ РАБОТА 18. ПРОВЕРКА ОТВЕТОВ НА УЧЕБНЫЕ ВОПРОСЫ
Тема: полиморфная проверка ответа.

Есть три типа вопросов, и у каждого свой способ проверки:
- ChoiceQuestion — сравнивает номер выбранного варианта;
- TextQuestion — сравнивает текст без учёта регистра и пробелов по краям;
- NumericQuestion — проверяет, попадает ли число в допустимую погрешность.

QuizSession не разбирается в типах вопросов. Он просто вызывает check() у каждого.
"""


class Question:
    def __init__(self, text):
        self.text = text

    def check(self, answer):
        raise NotImplementedError


class ChoiceQuestion(Question):
    def __init__(self, text, correct_option):
        super().__init__(text)
        self.correct_option = correct_option

    def check(self, answer):
        return answer == self.correct_option


class TextQuestion(Question):
    def __init__(self, text, correct_answer):
        super().__init__(text)
        self.correct_answer = correct_answer

    def check(self, answer):
        # strip() убирает пробелы по краям, lower() приводит к нижнему регистру.
        return str(answer).strip().lower() == self.correct_answer.strip().lower()


class NumericQuestion(Question):
    def __init__(self, text, correct_answer, tolerance):
        super().__init__(text)
        self.correct_answer = correct_answer
        self.tolerance = tolerance

    def check(self, answer):
        return abs(float(answer) - self.correct_answer) <= self.tolerance


class QuizSession:
    def __init__(self, questions):
        self.questions = questions

    def check_answers(self, answers):
        score = 0
        for question, answer in zip(self.questions, answers):
            is_correct = question.check(answer)
            print(f"{question.text}")
            print("Верно" if is_correct else "Неверно")
            if is_correct:
                score += 1
        print(f"Итог: {score} из {len(self.questions)} баллов")
        return score


# ДЕМОНСТРАЦИЯ
questions = [
    ChoiceQuestion("1. Какой вариант правильный? (правильный номер — 2)", 2),
    TextQuestion("2. Как называется язык программирования?", "Python"),
    NumericQuestion("3. Чему примерно равно число пи?", 3.1416, 0.01)
]

quiz = QuizSession(questions)

print("Проверка с одним неверным ответом:")
answers = [1, " python ", 3.14]  # Первый ответ неверный, остальные верные
quiz.check_answers(answers)

print("\nПроверка, когда все ответы верные:")
quiz.check_answers([2, " python ", 3.14])
