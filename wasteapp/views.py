from django.shortcuts import render


def home(request):

    result = ""
    tip = ""

    if request.method == "POST":

        item = request.POST.get("item", "").lower()

        if "plastic" in item or "bottle" in item or "bag" in item:
            result = "♻️ Recyclable Plastic"
            tip = "Wash plastic before recycling."

        elif "paper" in item or "book" in item or "newspaper" in item:
            result = "📄 Recyclable Paper"
            tip = "Recycle dry paper separately."

        elif "glass" in item:
            result = "🍾 Glass Waste"
            tip = "Separate glass by colour."

        elif "metal" in item or "can" in item:
            result = "🥫 Metal Waste"
            tip = "Crush cans before recycling."

        elif "banana" in item or "food" in item or "vegetable" in item:
            result = "🌱 Organic Waste"
            tip = "Compost food waste."

        elif "mobile" in item or "battery" in item or "charger" in item or "laptop" in item:
            result = "💻 E-Waste"
            tip = "Take e-waste to an authorised recycling centre."

        else:
            result = "❓ Unknown Waste"
            tip = "Dispose of waste responsibly."

    return render(request, "home.html", {
        "result": result,
        "tip": tip,
    })