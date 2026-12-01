
from django.shortcuts import render
from django.http import Http404


def home(request):
    return render(request, "pages/index.html")


def surprise(request):
    return render(request, "pages/surprise.html")



def moments(request):
    photos = [
        {
            "src": "images/moment1.jpg",
            "caption": "A little moment of happiness 🌷"
        },
        {
            "src": "images/moment2.jpg",
            "caption": "A memory to keep forever 💗"
        },
        {
            "src": "images/moment3.jpg",
            "caption": "Beautiful moments, beautiful memories 🌹"
        },
    ]

    return render(request, "pages/moments.html", {
        "photos": photos
    })


def memories(request):

    photos = [
        {
            "src": "images/memory.jpg",
            "caption": "A beautiful little memory ❤️"
        },
        {
            "src": "images/memory2.jpg",
            "caption": "A smile worth remembering 🌷"
        },
        {
            "src": "images/memory3.jpg",
            "caption": "Some moments stay forever 🌹"
        },
    ]

    videos = [
        {
            "src": "videos/memory1.mp4",
            "caption": "A little video memory 💗"
        },
    ]

    return render(
        request,
        "pages/memories.html",
        {
            "photos": photos,
            "videos": videos
        }
    )


def question(request):
    return render(request, "pages/question.html")



def answer(request, choice):

    results = {
        "yes": {
            "heading": "Mujhe to bas apka Voice Note pasand hai! 🦋",
            "image": "images/answer1.jpg",
            "message": "🌸",
        },

        "maybe": {
            "heading": "Mujhe to bas apka Voice Note pasand hai! 🌷",
            "image": "images/answer2.jpg",
            "message": "🌸",
        },

        "always": {
            "heading": "Mujhe to bas apka Voice Note pasand hai! 🦋",
            "image": "images/answer3.jpg",
            "message": "🌸",
        },
    }

    result = results.get(choice)

    if result is None:
        from django.http import Http404
        raise Http404("Answer not found")

    return render(request, "pages/answer.html", {
        "result": result
    })