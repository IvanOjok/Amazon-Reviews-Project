from mrjob.job import MRJob

class MapAverageRatingToProduct(MRJob):

    def mapper(self, _, line):
        # Split tab-separated values
        (marketplace,customer_id,review_id,product_id,product_parent,
        product_title,product_category,star_rating,helpful_votes,
        total_votes,vine,verified_purchase,review_headline,review_body,
        review_date) = line.strip().split('\t')

        yield (product_id, product_title), int(star_rating)

    def reducer(self, product, star_rating):
        pid, pname = product
        elements = list(star_rating)
        if len(elements) > 0:
            average = sum(elements)/len(elements)
        else:
            average = 0
            
        yield pid, (average, pname)

if __name__ == '__main__':
    MapAverageRatingToProduct.run()
