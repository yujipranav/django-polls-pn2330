from django.test import TestCase
from django.utils import timezone
from .models import Question

class QuestionModelTests(TestCase):

    def test_question_creation(self):
        """Test that we can create a question"""
        question = Question.objects.create(
            question_text="Test question?",
            pub_date=timezone.now()
        )
        self.assertEqual(question.question_text, "Test question?")
        
    def test_question_str(self):
        """Test the string representation of a question"""
        question = Question.objects.create(
            question_text="What's up?",
            pub_date=timezone.now()
        )
        self.assertEqual(str(question), "What's up?")
