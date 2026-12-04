from flask import Flask, jsonify
from nltk.sentiment.vader import SentimentIntensityAnalyzer
import nltk

app = Flask(__name__)

nltk.download('vader_lexicon')
analyzer = SentimentIntensityAnalyzer()

@app.route('/analyze/<text>')
def analyze(text):
    scores = analyzer.polarity_scores(text)

    if scores['compound'] >= 0.05:
        sentiment = 'positive'
    elif scores['compound'] <= -0.05:
        sentiment = 'negative'
    else:
        sentiment = 'neutral'

    return jsonify({
        "sentiment": sentiment
    })

if __name__ == '__main__':
    app.run(port=5050)