from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    pass
    
category_choices =  {
        ("tech", "Technology"),
        ("home", "Home"),
        ("fashion", "Fashion"),
        ("books", "Books"),
        ("car", "Automotive"),
        ("other", "Other")
}
class Listing(models.Model):
    title = models.CharField(max_length=64)
    description = models.CharField(max_length=120)
    url = models.URLField(null=True, blank=True)
    category = models.CharField(max_length=64, choices=category_choices)
    starting_bid = models.IntegerField(default=0)
    user_seller = models.ForeignKey(User, on_delete=models.CASCADE, related_name="listings_on_sale")
    user_buyer = models.ForeignKey(User, on_delete=models.CASCADE, related_name="listings_bought", null=True, blank=True)
    watchers = models.ManyToManyField(User, related_name="watchlist", blank=True)
    status = models.CharField(default="Open")

    def __str__(self):
        return f"Listing no. {self.id}: {self.title} - {self.description}"


class Bid(models.Model):
    amount= models.IntegerField()
    bidder= models.ForeignKey(User, on_delete=models.CASCADE, related_name="bids")
    listing = models.ForeignKey(Listing, on_delete=models.CASCADE, related_name="bids")
    date = models.DateTimeField(auto_now_add=True)


class Comment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="comments")
    listing = models.ForeignKey(Listing, on_delete=models.CASCADE, related_name="comments")
    content = models.CharField(max_length=124)

    def __str__(self):
        return f"{self.listing}:{self.user} - {self.content}"
    

