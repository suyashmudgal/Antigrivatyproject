import re
import nltk
from collections import Counter
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize, sent_tokenize

# Ensure NLTK data is downloaded
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

class AnalyticsEngine:
    @staticmethod
    def clean_text(text):
        """
        Basic text cleaning: lowercasing, removing special chars.
        """
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text).strip()
        return text

    @staticmethod
    def analyze_text(text):
        """
        Perform basic EDA: word count, frequency, question segmentation.
        """
        cleaned_text = AnalyticsEngine.clean_text(text)
        
        # Tokenization
        tokens = word_tokenize(cleaned_text.lower())
        words = [word for word in tokens if word.isalnum()]
        
        # Stopword removal
        stop_words = set(stopwords.words('english'))
        filtered_words = [w for w in words if w not in stop_words]
        
        # Word Frequency
        word_freq = Counter(filtered_words).most_common(20)
        
        # Bigrams (simple implementation)
        bigrams = []
        if len(filtered_words) > 1:
            for i in range(len(filtered_words)-1):
                bigrams.append(f"{filtered_words[i]} {filtered_words[i+1]}")
        bigram_freq = Counter(bigrams).most_common(10)
        
        # Question Segmentation (Heuristic)
        questions = AnalyticsEngine.extract_questions(text)
        
        return {
            'word_count': len(words),
            'char_count': len(text),
            'top_words': word_freq,
            'top_bigrams': bigram_freq,
            'questions': questions,
            'num_questions': len(questions)
        }

    @staticmethod
    def extract_questions(text):
        """
        Extract questions based on patterns like 'Q1.', '1.', '?', etc.
        """
        questions = []
        # Split by newlines first to preserve structure
        lines = text.split('\n')
        
        # Regex for question start: "Q1.", "1.", "(a)"
        question_pattern = re.compile(r'^\s*(Q\d+|Q\.\d+|\d+\.|[a-z]\))\s+')
        
        current_question = []
        
        for line in lines:
            line = line.strip()
            if not line:
                continue
                
            if question_pattern.match(line) or line.endswith('?'):
                if current_question:
                    questions.append(" ".join(current_question))
                    current_question = []
                current_question.append(line)
            else:
                if current_question:
                    current_question.append(line)
        
        if current_question:
            questions.append(" ".join(current_question))
            
        return questions
