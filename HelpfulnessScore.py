from mrjob.job import MRJob

class MRReviewHepfulnessSCore(MRJob):

    def mapper(self, _, line):
        (marketplace,customer_id,review_id,product_id,product_parent,
        product_title,product_category,star_rating,helpful_votes,
        total_votes, vine,verified_purchase,review_headline,review_body,
        review_date) = line.strip().split('\t')

        mydict = {'helpful': int(helpful_votes), 'total': int(total_votes)}

        yield (review_id,review_headline), mydict

    def reducer(self, review, mydict):
        rid, rheadline = review
        total_r_list = list(mydict)

        helpful_votes = 0
        total_votes = 0
        for i in total_r_list:
            for k, v in i.items():
                if k == 'helpful':
                    helpful_votes += v
                elif k == 'total':
                    total_votes += v

        if total_votes>0:
            score = helpful_votes/total_votes
        else:
            score = 0
     
        yield rid, (score, rheadline)

if __name__ == '__main__':
    MRReviewHepfulnessSCore.run()
