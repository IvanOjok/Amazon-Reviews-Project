from mrjob.job import MRJob

class MapReviewToId(MRJob):

    def mapper(self, _, line):
        # Split tab-separated values to variables
        (marketplace,customer_id,review_id,product_id,product_parent,
        product_title,product_category,star_rating,helpful_votes,
        total_votes,vine,verified_purchase,review_headline,review_body,
        review_date) = line.strip().split('\t')

        # map every review to a product
        yield (product_id, product_title), review_id

        
    def reducer(self, product, review_id):
        # Count all reviews assigned to each product 
        reviews = len(list(review_id))
        pid, name = product
        yield pid, (reviews, name)

if __name__ == '__main__':
    MapReviewToId.run()
