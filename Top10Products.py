from mrjob.job import MRJob
from mrjob.step import MRStep

class MRTop10Products(MRJob):
    
    def steps(self):
        return [
            MRStep(
                mapper=self.mapper_count_reviews,
                reducer=self.reducer_count_reviews),
            MRStep(
                mapper=self.mapper_top10,
                reducer=self.reducer_top10)
        ]
    

    def mapper_count_reviews(self, _, line):
        (marketplace,customer_id,review_id,product_id,product_parent,
        product_title,product_category,star_rating,helpful_votes,
        total_votes,vine,verified_purchase,review_headline,review_body,
        review_date) = line.strip().split('\t')

        yield (product_id,product_title) , review_id

    def reducer_count_reviews(self, product, review_id):
        total_reviews = len(list(review_id))
        yield None, (total_reviews, product)

    
    def mapper_top10(self, _, product_count):
        yield None, product_count

    def reducer_top10(self, _, product_counts):
        top10 = sorted(product_counts)[-11:-1]

        for total_reviews, product in top10:
            pid, name = product
            yield pid, (total_reviews, name)
    

if __name__ == '__main__':
    MRTop10Products.run()
