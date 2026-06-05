import sys
import shlex

# Dynamically patch the missing pipes module for Python 3.13 compatibility
if 'pipes' not in sys.modules:
    sys.modules['pipes'] = shlex
    

import nltk

from mrjob.job import MRJob
from mrjob.step import MRStep
from nltk.sentiment import SentimentIntensityAnalyzer

nltk.download('vader_lexicon')

class MRReviewSentiment(MRJob):
    

    def mapper(self, _, line):
        (marketplace,customer_id,review_id,product_id,product_parent,
        product_title,product_category,star_rating,helpful_votes,
        total_votes, vine,verified_purchase,review_headline,review_body,
        review_date) = line.strip().split('\t')

        yield review_id, str(review_body)

    def reducer(self, review_id, review_body):
        listbody = list(review_body)

        sia = SentimentIntensityAnalyzer()
        sentiment = ''
        
        for i in listbody:
            scores = sia.polarity_scores(i)

            final_score = scores['compound']
            if final_score >= 0.6:
                sentiment = "Positive"
            elif final_score <= 0.3:
                sentiment = "Negative"
            else:
                sentiment = "Neutral"
        
        yield None, (review_id, sentiment)
    

if __name__ == '__main__':
    MRReviewSentiment.run()
