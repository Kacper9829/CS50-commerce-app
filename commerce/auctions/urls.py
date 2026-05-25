from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("login", views.login_view, name="login"),
    path("logout", views.logout_view, name="logout"),
    path("register", views.register, name="register"),
    path("new_listing/", views.create_listing, name="create_listing"),
    path("index/", views.index, name="index"),
    path("watchlist/", views.watchlist, name="watchlist"),
    path("categories/", views.categories, name="categories"),
    path("select_category/", views.select_category, name="select_category"),
    path("<int:listing_id>/make_bid", views.make_bid, name="make_bid"),
    path("<int:listing_id>/listing", views.listing_view, name="listing"),
    path("<int:listing_id>/add_remove_watchlist", views.add_remove_watchlist, name="add_remove_watchlist"),
    path("<int:listing_id>/close_bid", views.close_bid, name="close_bid"),
    path("<int:listing_id>/add_comment", views.add_comment, name="add_comment")
]
