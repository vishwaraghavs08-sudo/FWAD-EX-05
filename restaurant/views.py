from django.shortcuts import render

MENU_ITEMS = [
    {
        "name": "Ghee Roast Masala Dosa",
        "category": "South Indian Classics",
        "price": "₹180",
        "image": "restaurant/images/dosa.jpg",
        "description": "Crisp golden crepe folded with spiced potato masala, served with sambar and coconut chutneys.",
    },
    {
        "name": "Malabar Chicken Biryani",
        "category": "Signature Rice",
        "price": "₹320",
        "image": "restaurant/images/biryani.svg",
        "description": "Fragrant jeerakasala rice layered with slow-cooked spiced chicken, caramelized onions, and raita.",
    },
    {
        "name": "Paneer Tikka Masala",
        "category": "Chef's Curries",
        "price": "₹270",
        "image": "restaurant/images/paneer_tikka.jpg",
        "description": "Char-grilled cottage cheese cubes simmered in a velvety spiced tomato and cashew gravy.",
    },
    {
        "name": "Old Delhi Butter Chicken",
        "category": "Chef's Curries",
        "price": "₹310",
        "image": "restaurant/images/butter_chicken.jpg",
        "description": "Tandoor-roasted chicken tikka folded into rich fenugreek-scented makhani butter sauce.",
    },
    {
        "name": "Chettinad Prawn Pepper Roast",
        "category": "Coastal Specials",
        "price": "₹390",
        "image": "restaurant/images/prawn_roast.jpg",
        "description": "Jumbo prawns pan-tossed with freshly cracked Tellicherry pepper, shallots, and curry leaves.",
    },
    {
        "name": "Garlic Butter Naan",
        "category": "Tandoor Breads",
        "price": "₹75",
        "image": "restaurant/images/naan.jpg",
        "description": "Hand-stretched clay-oven flatbread brushed with roasted garlic ghee and fresh coriander.",
    },
    {
        "name": "Mallipoo Idli & Sambar",
        "category": "South Indian Classics",
        "price": "₹120",
        "image": "restaurant/images/idli.svg",
        "description": "Pillow-soft steamed rice cakes paired with aromatic drumstick sambar and trio of chutneys.",
    },
    {
        "name": "Kerala Claypot Fish Curry",
        "category": "Coastal Specials",
        "price": "₹350",
        "image": "restaurant/images/fish_curry.svg",
        "description": "Tender seer fish simmered in tangy kudampuli tamarind, roasted spices, and coconut milk.",
    },
    {
        "name": "Traditional Royal Veg Thali",
        "category": "Full Meals",
        "price": "₹260",
        "image": "restaurant/images/veg_thali.svg",
        "description": "Wholesome platter featuring steamed rice, sambar, kootu, poriyal, rasam, appalam, and payasam.",
    },
    {
        "name": "Kumbakonam Filter Coffee",
        "category": "Beverages",
        "price": "₹65",
        "image": "restaurant/images/filter_coffee.svg",
        "description": "Freshly brewed Chikmagalur decoction frothed with farm milk in a traditional brass davara.",
    },
    {
        "name": "Saffron Pistachio Gulab Jamun",
        "category": "Desserts",
        "price": "₹130",
        "image": "restaurant/images/gulab_jamun.svg",
        "description": "Warm melt-in-mouth khoya dumplings soaked in cardamom rose syrup with toasted pistachios.",
    },
    {
        "name": "Alphonso Mango Lassi",
        "category": "Beverages",
        "price": "₹140",
        "image": "restaurant/images/mango_lassi.svg",
        "description": "Chilled churned yogurt blended with Alphonso mango pulp, saffron strands, and crushed nuts.",
    },
]

TEAM_MEMBERS = [
    {
        "name": "Arjun Narayanan",
        "designation": "Founder & Managing Director",
        "image": "restaurant/images/staff_1.svg",
        "bio": "Oversees culinary vision, sourcing partnerships, and guest hospitality across Spice & Ember.",
    },
    {
        "name": "Chef Karthikeyan Iyer",
        "designation": "Executive Head Chef",
        "image": "restaurant/images/staff_2.svg",
        "bio": "20+ years crafting heirloom South Indian and coastal recipes with modern plating.",
    },
    {
        "name": "Chef Ananya Menon",
        "designation": "Senior Sous Chef",
        "image": "restaurant/images/staff_3.svg",
        "bio": "Leads coastal seafood, Chettinad spice blending, and daily tasting menu execution.",
    },
    {
        "name": "Raghavendra Rao",
        "designation": "Restaurant General Manager",
        "image": "restaurant/images/staff_4.svg",
        "bio": "Manages dining room operations, private banquets, and service excellence.",
    },
    {
        "name": "Chef Meenakshi Sundaram",
        "designation": "Head Pastry & Dessert Chef",
        "image": "restaurant/images/staff_5.svg",
        "bio": "Specializes in artisanal Indian mithai, payasams, and seasonal plated desserts.",
    },
    {
        "name": "Priyadharshini S",
        "designation": "Hospitality & Operations Lead",
        "image": "restaurant/images/staff_6.svg",
        "bio": "Coordinates table reservations, customer relations, and quality assurance.",
    },
]


def _base_context(active_page: str) -> dict:
    return {
        "active_page": active_page,
        "restaurant_name": "Spice & Ember",
        "student_name": "S Vishwaraghav",
        "register_number": "26010618",
    }


def home(request):
    """Render the Spice & Ember Home page."""
    return render(request, "restaurant/home.html", _base_context("home"))


def menu(request):
    """Render the Menu page with at least 12 food items."""
    context = _base_context("menu")
    context["menu_items"] = MENU_ITEMS
    return render(request, "restaurant/menu.html", context)


def administration(request):
    """Render the Administration page with 6 team members."""
    context = _base_context("administration")
    context["team_members"] = TEAM_MEMBERS
    return render(request, "restaurant/administration.html", context)


def contact(request):
    """Render the Contact Us page with address, phone, email, and reservation form."""
    context = _base_context("contact")
    context["submitted"] = False
    if request.method == "POST":
        context["submitted"] = True
        context["guest_name"] = request.POST.get("name", "").strip()
    return render(request, "restaurant/contact.html", context)
