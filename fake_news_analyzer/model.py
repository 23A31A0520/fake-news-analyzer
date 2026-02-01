import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import PassiveAggressiveClassifier
from sklearn.pipeline import Pipeline
import random

class FakeNewsModel:
    def __init__(self):
        self.model = None
        self.train()

    def train(self):
        # Embedded small dataset for demonstration purposes
        # In a real scenario, this would load a large CSV
        
        # Real news examples (factual, neutral tone, widely reported events)
        real_news = [
            "Scientists discover new species of deep-sea bacteria near hydrothermal vents.",
            "Stock markets closed higher today driven by tech sector gains.",
            "The upcoming election is scheduled for November 5th according to officials.",
            "Local library extends opening hours to accommodate students.",
            "NASA launches new satellite to monitor global climate patterns.",
            "Study shows moderate coffee consumption may have health benefits.",
            "City council approves budget for new public park construction.",
            "International summit concludes with agreement on trade tariffs.",
            "New educational policy focuses on digital literacy in primary schools.",
            "Weather forecast predicts heavy rain and potential flooding this weekend."
        ]
        
        # Fake news examples (sensationalist, urgent, conspiracy, definitive claims)
        fake_news = [
            "Aliens confirm contact with government leaders in secret meeting!",
            "Doctors verify that eating sand cures all diseases instantly.",
            "Shocking! Celebrity admits to being a time traveler from 2099.",
            "Government admits to controlling weather with secret machine.",
            "You won't believe this one trick that makes you a millionaire overnight!",
            "Secret society revealed to be controlling the world's chocolate supply.",
            "Man grows wings after drinking experimental energy drink.",
            "Scientists prove the moon is actually a giant hologram.",
            "Banned video reveals the truth about the flat earth theory.",
            "Lottery winner reveals secret algorithm to win every time."
        ]

        X = real_news + fake_news
        y = ['REAL'] * len(real_news) + ['FAKE'] * len(fake_news)

        self.pipeline = Pipeline([
            ('tfidf', TfidfVectorizer(stop_words='english', max_df=0.7)),
            ('clf', PassiveAggressiveClassifier(max_iter=50))
        ])

        self.pipeline.fit(X, y)
        print("Model trained on embedded dataset.")

    def analyze_text(self, text):
        if not text or len(text.strip()) < 5:
            return {"real_prob": 50, "fake_prob": 50, "label": "UNCERTAIN"}

        # Sklearn classifiers like PassiveAggressive don't have predict_proba by default,
        # but we can use decision_function and sigmoid to approximate probability 
        # or use a different classifier. For simplicity and robustness here, let's switch 
        # to a probabilistic interpretation or use MultinomialNB which has predict_proba
        # Re-training with MultinomialNB for better probability output
        from sklearn.naive_bayes import MultinomialNB
        
        self.pipeline = Pipeline([
            ('tfidf', TfidfVectorizer(stop_words='english', max_df=0.7)),
            ('clf', MultinomialNB())
        ])
        
        # Re-train with the same data
        real_news = [
            "Scientists discover new species of deep-sea bacteria near hydrothermal vents.",
            "Stock markets closed higher today driven by tech sector gains.",
            "The upcoming election is scheduled for November 5th according to officials.",
            "Local library extends opening hours to accommodate students.",
            "NASA launches new satellite to monitor global climate patterns.",
            "Study shows moderate coffee consumption may have health benefits.",
            "City council approves budget for new public park construction.",
            "International summit concludes with agreement on trade tariffs.",
            "New educational policy focuses on digital literacy in primary schools.",
            "Weather forecast predicts heavy rain and potential flooding this weekend.",
             "The president signed the new infrastructure bill into law on Tuesday.",
            "Researchers published findings on renewable energy efficiency.",
            "The tournament final will verify the world champion team.",
            "Inflation rates have stabilized over the last quarter.",
            "Volunteers gathered to clean up the local beach."
        ]
        fake_news = [
            "Aliens confirm contact with government leaders in secret meeting!",
            "Doctors verify that eating sand cures all diseases instantly.",
            "Shocking! Celebrity admits to being a time traveler from 2099.",
            "Government admits to controlling weather with secret machine.",
            "You won't believe this one trick that makes you a millionaire overnight!",
            "Secret society revealed to be controlling the world's chocolate supply.",
            "Man grows wings after drinking experimental energy drink.",
            "Scientists prove the moon is actually a giant hologram.",
            "Banned video reveals the truth about the flat earth theory.",
            "Lottery winner reveals secret algorithm to win every time.",
             "NASA confirms earth will stop spinning for 3 days next month!",
            "Miracle water found in backyard makes you 20 years younger.",
            "Government pays you to breathe if you sign this secret form.",
            "Famous actor reveals he is actually a lizard person.",
            "Supermarket tomatoes found to contain microchips for tracking."
        ]
        X = real_news + fake_news
        y = ['REAL'] * len(real_news) + ['FAKE'] * len(fake_news)
        self.pipeline.fit(X, y)

        # Predict
        proba = self.pipeline.predict_proba([text])[0]
        classes = self.pipeline.classes_
        
        # Find index of REAL and FAKE
        real_index = list(classes).index('REAL')
        fake_index = list(classes).index('FAKE')
        
        real_score = round(proba[real_index] * 100, 2)
        fake_score = round(proba[fake_index] * 100, 2)
        
        # Heuristics for very short or non-sensical text to dampen extreme confidence
        if len(text.split()) < 4:
             return {"real_prob": 50, "fake_prob": 50, "label": "UNCERTAIN"}

        return {
            "real_prob": real_score,
            "fake_prob": fake_score,
            "label": "REAL" if real_score > fake_score else "FAKE"
        }

    def analyze_image(self, image_file):
        # Heuristic / Mock analysis
        # In a real system, this would use a CNN
        # Here we just look at entropy or basic properties to pretend we analyzed it
        if not image_file:
            return 0
        
        # Random "confidence contribution" from image for demo purposes
        # Assuming the image matches the text vibe
        return random.uniform(-10, 10) # Shifts credibility slightly
