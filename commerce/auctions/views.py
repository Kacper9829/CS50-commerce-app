from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import IntegrityError
from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from django.forms import ModelForm, NumberInput, TextInput
from django.db.models import Max
from .models import User, Listing, Bid, Comment

class BidForm(ModelForm):
    class Meta:
        model = Bid
        fields = ["amount"]
        labels = {"amount": "Amount"}
        widgets = {
            "amount": NumberInput(attrs=
                {"class": "form-control",
                "style": "max-width: 200px;"
                })
            }

class New_Listing_Form(ModelForm):
    class Meta:
        model = Listing
        fields = ["title", "description", "url", "category", "starting_bid"]
        labels = {
            "title": "Title",
            "description": "Description",
            "url": "Image URL",
            "category":"Category",
            "starting_bid":"Starting bid $"
        }


class NewCommentForm(ModelForm):
    class Meta:
        model = Comment
        fields = ["content"]
        widget = {
            "content": TextInput(attrs=
                {"class":"form-control",
                 "style": "max-width: 200px;"
                })
        }


def index(request):
    listings = Listing.objects.filter(status="Open").annotate(current_bid=Max("bids__amount"))
    return render(request, "auctions/index.html", {
        "listings": listings
    })

@login_required
def make_bid(request, listing_id):
    listing = get_object_or_404(Listing, id=listing_id)
    current_highest_bid = Bid.objects.filter(listing=listing).order_by("-amount").first()
    if request.method == "POST":
        bid_form = BidForm(request.POST)
        if bid_form.is_valid():
            amount = bid_form.cleaned_data["amount"]
            if (listing.starting_bid <= amount) and (current_highest_bid is None or amount > current_highest_bid.amount):
                bid = bid_form.save(commit=False)
                bid.bidder = request.user
                bid.listing = listing
                bid.save()
                messages.success(request, "Your bid was placed")
                return redirect("listing", listing_id=listing_id)
            else:
                messages.success(request, "Your bid must higher than the current bid and starting bid !")
                return redirect("listing", listing_id=listing_id)
    else:
        bid_form = BidForm()
    
    return redirect("listing", listing_id=listing_id)

@login_required
def close_bid(request, listing_id):
    listing = get_object_or_404(Listing, id=listing_id)
    bid = Bid.objects.filter(listing=listing).order_by('-amount').first()
    if request.method == "POST":
        listing.user_buyer = bid.bidder
        listing.status = "Closed"
        listing.save()
        messages.success(request, "Your bid was closed")
        return redirect("listing", listing_id=listing_id)
    

    return redirect("listing", listing_id=listing_id)


@login_required
def watchlist(request):
    watchlisted_listings = Listing.objects.filter(watchers=request.user)

    if watchlisted_listings is None:
        messages.error("Your watchlist is empty.")
    else:
        return render(request, "auctions/watchlist.html", {
            "watchlisted_listings":watchlisted_listings
        })

@login_required   
def add_remove_watchlist(request, listing_id):
    listing = get_object_or_404(Listing, id=listing_id)
    if request.method == "POST":
        if request.user in listing.watchers.all():
            listing.watchers.remove(request.user)
            messages.success(request, "Removed from watchlist")
            return redirect("listing", listing_id=listing_id)
        else:
            listing.watchers.add(request.user)
            messages.success(request, "Added to watchlist")
            return redirect("listing", listing_id=listing_id)
    
    return redirect("listing", listing_id=listing_id)


@login_required
def create_listing(request): 
    if request.method == "POST":

        form = New_Listing_Form(request.POST)
        if form.is_valid():
            listing = Listing(
                title=form.cleaned_data["title"], 
                description=form.cleaned_data["description"], 
                url=form.cleaned_data["url"], 
                category=form.cleaned_data["category"],
                starting_bid=form.cleaned_data["starting_bid"], 
                user_seller=request.user)
            listing.save()
            return redirect("listing", listing.pk)
    else:
        form = New_Listing_Form()
        
    return render(request, "auctions/new_listing.html", {"form":form})


def listing_view(request, listing_id):
    search_listing = Listing.objects.get(pk=listing_id)
    bid = Bid.objects.filter(listing=search_listing).order_by("-amount").first()
    comments = Comment.objects.filter(listing=search_listing)
    comment_form = NewCommentForm()
    bid_form = BidForm()
    return render(request, "auctions/listing.html", {
        "listing": search_listing,
        "bid_form":bid_form,
        "current_bid": bid,
        "comments":comments,
        "comment_form":comment_form
    })

@login_required
def add_comment(request, listing_id):
    listing = get_object_or_404(Listing, id=listing_id)
    if request.method == "POST":
        comment_form = NewCommentForm(request.POST)
        if comment_form.is_valid():
            comment = comment_form.save(commit=False)
            comment.user = request.user
            comment.listing = listing
            comment.save()
            messages.success(request, "Comment added")
            return redirect("listing", listing_id=listing_id)
    else:
        comment_form = NewCommentForm()
        return redirect("listing", listing_id=listing_id)


def categories(request):
    all_listings = Listing.objects.filter(status="Open")
    return render(request, "auctions/categories.html",{
        "all_listings":all_listings
        })

def select_category(request):
    if request.method == "POST":
        category = request.POST.get("category")
        listings = Listing.objects.filter(category=category, status="Open")
        all_listings = Listing.objects.all()
        return render(request, "auctions/categories.html",{
            "listings":listings,
            "all_listings":all_listings
        })
    
def login_view(request):
    if request.method == "POST":

        # Attempt to sign user in
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(request, username=username, password=password)

        # Check if authentication successful
        if user is not None:
            login(request, user)
            return HttpResponseRedirect(reverse("index"))
        else:
            return render(request, "auctions/login.html", {
                "message": "Invalid username and/or password."
            })
    else:
        return render(request, "auctions/login.html")
    

def logout_view(request):
    logout(request)
    return HttpResponseRedirect(reverse("index"))


def register(request):
    if request.method == "POST":
        username = request.POST["username"]
        email = request.POST["email"]

        # Ensure password matches confirmation
        password = request.POST["password"]
        confirmation = request.POST["confirmation"]
        if password != confirmation:
            return render(request, "auctions/register.html", {
                "message": "Passwords must match."
            })

        # Attempt to create new user
        try:
            user = User.objects.create_user(username, email, password)
            user.save()
        except IntegrityError:
            return render(request, "auctions/register.html", {
                "message": "Username already taken."
            })
        login(request, user)
        return HttpResponseRedirect(reverse("index"))
    else:
        return render(request, "auctions/register.html")

