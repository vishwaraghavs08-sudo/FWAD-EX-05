# Ex.05 Complex Problem: Restaurant Website

## AIM

To design and develop a responsive multi-page Restaurant website (**Spice & Ember — Coastal & South Indian Kitchen**) using pure HTML, CSS, and Django templates without external CSS or JavaScript frameworks.

## COLOR SCHEME

| Role | Color Name | Hex Code | Usage |
| :--- | :--- | :--- | :--- |
| Primary | Deep Forest Green | `#1B4332` | Navigation bar, section headings, brand emblem, footer accents |
| Accent | Saffron Gold | `#D97706` | Active nav links, CTA buttons, prices, designation titles, borders |
| Highlight | Soft Amber Cream | `#FDE68A` | Hero headline and form section underlines |
| Background | Warm Ivory | `#FAF7F2` | Page canvas background for warm editorial readability |
| Surface | Crisp White | `#FFFFFF` | Cards, panels, and input containers |
| Body Text | Dark Espresso | `#1F2937` | Primary typography and menu titles |
| Border | Warm Sand | `#E5E0D8` | Card borders and subtle dividers |

## DESIGN STEPS

**Step 1:** Requirement collection — defined 4 navigation pages (`Home`, `Menu` with 12 dishes, `Administration` with 6 team members, and `Contact Us` with address, phone, email, and reservation form).

**Step 2:** Created the Django project (`RestaurantProject`) and application (`restaurant`), and wired URL routes in `RestaurantProject/urls.py`.

**Step 3:** Authored semantic HTML templates (`base.html`, `home.html`, `menu.html`, `administration.html`, `contact.html`) using zero external CSS/JS libraries.

**Step 4:** Styled the layout with hand-written CSS (`restaurant/static/restaurant/css/style.css`) using the Deep Forest Green, Saffron Gold, and Warm Ivory color scheme, custom banner image (`banner.jpg`), and footer credit (`S Vishwaraghav (26010618)`).

**Step 5:** Tested all routes, image loading, and responsive layouts in headless browser and Django test suite.

**Step 6:** Verified the website locally via `python manage.py runserver`.

## PROJECT STRUCTURE

```text
FWAD-EX-05/
├── RestaurantProject/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── restaurant/
│   ├── static/
│   │   └── restaurant/
│   │       ├── css/
│   │       │   └── style.css
│   │       └── images/
│   ├── templates/
│   │   └── restaurant/
│   │       ├── base.html
│   │       ├── home.html
│   │       ├── menu.html
│   │       ├── administration.html
│   │       └── contact.html
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   └── views.py
├── output/
│   ├── home.png
│   ├── menu.png
│   ├── administration.png
│   └── contact.png
├── db.sqlite3
├── manage.py
├── requirements.txt
└── README.md
```

## HOW TO RUN

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py test
python manage.py runserver
```

Open `http://127.0.0.1:8000/` in your browser.

## PROGRAM

### `RestaurantProject/urls.py`

```python
from django.contrib import admin
from django.urls import path
from restaurant import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('menu/', views.menu, name='menu'),
    path('administration/', views.administration, name='administration'),
    path('contact/', views.contact, name='contact'),
]
```

### `restaurant/views.py`

```python
from django.shortcuts import render

MENU_ITEMS = [
    {"name": "Ghee Roast Masala Dosa", "category": "South Indian Classics", "price": "₹180", "image": "restaurant/images/dosa.jpg", "description": "Crisp golden crepe folded with spiced potato masala, served with sambar and coconut chutneys."},
    {"name": "Malabar Chicken Biryani", "category": "Signature Rice", "price": "₹320", "image": "restaurant/images/biryani.svg", "description": "Fragrant jeerakasala rice layered with slow-cooked spiced chicken, caramelized onions, and raita."},
    {"name": "Paneer Tikka Masala", "category": "Chef's Curries", "price": "₹270", "image": "restaurant/images/paneer_tikka.jpg", "description": "Char-grilled cottage cheese cubes simmered in a velvety spiced tomato and cashew gravy."},
    {"name": "Old Delhi Butter Chicken", "category": "Chef's Curries", "price": "₹310", "image": "restaurant/images/butter_chicken.jpg", "description": "Tandoor-roasted chicken tikka folded into rich fenugreek-scented makhani butter sauce."},
    {"name": "Chettinad Prawn Pepper Roast", "category": "Coastal Specials", "price": "₹390", "image": "restaurant/images/prawn_roast.jpg", "description": "Jumbo prawns pan-tossed with freshly cracked Tellicherry pepper, shallots, and curry leaves."},
    {"name": "Garlic Butter Naan", "category": "Tandoor Breads", "price": "₹75", "image": "restaurant/images/naan.jpg", "description": "Hand-stretched clay-oven flatbread brushed with roasted garlic ghee and fresh coriander."},
    {"name": "Mallipoo Idli & Sambar", "category": "South Indian Classics", "price": "₹120", "image": "restaurant/images/idli.svg", "description": "Pillow-soft steamed rice cakes paired with aromatic drumstick sambar and trio of chutneys."},
    {"name": "Kerala Claypot Fish Curry", "category": "Coastal Specials", "price": "₹350", "image": "restaurant/images/fish_curry.svg", "description": "Tender seer fish simmered in tangy kudampuli tamarind, roasted spices, and coconut milk."},
    {"name": "Traditional Royal Veg Thali", "category": "Full Meals", "price": "₹260", "image": "restaurant/images/veg_thali.svg", "description": "Wholesome platter featuring steamed rice, sambar, kootu, poriyal, rasam, appalam, and payasam."},
    {"name": "Kumbakonam Filter Coffee", "category": "Beverages", "price": "₹65", "image": "restaurant/images/filter_coffee.svg", "description": "Freshly brewed Chikmagalur decoction frothed with farm milk in a traditional brass davara."},
    {"name": "Saffron Pistachio Gulab Jamun", "category": "Desserts", "price": "₹130", "image": "restaurant/images/gulab_jamun.svg", "description": "Warm melt-in-mouth khoya dumplings soaked in cardamom rose syrup with toasted pistachios."},
    {"name": "Alphonso Mango Lassi", "category": "Beverages", "price": "₹140", "image": "restaurant/images/mango_lassi.svg", "description": "Chilled churned yogurt blended with Alphonso mango pulp, saffron strands, and crushed nuts."},
]

TEAM_MEMBERS = [
    {"name": "Arjun Narayanan", "designation": "Founder & Managing Director", "image": "restaurant/images/staff_1.svg", "bio": "Oversees culinary vision, sourcing partnerships, and guest hospitality across Spice & Ember."},
    {"name": "Chef Karthikeyan Iyer", "designation": "Executive Head Chef", "image": "restaurant/images/staff_2.svg", "bio": "20+ years crafting heirloom South Indian and coastal recipes with modern plating."},
    {"name": "Chef Ananya Menon", "designation": "Senior Sous Chef", "image": "restaurant/images/staff_3.svg", "bio": "Leads coastal seafood, Chettinad spice blending, and daily tasting menu execution."},
    {"name": "Raghavendra Rao", "designation": "Restaurant General Manager", "image": "restaurant/images/staff_4.svg", "bio": "Manages dining room operations, private banquets, and service excellence."},
    {"name": "Chef Meenakshi Sundaram", "designation": "Head Pastry & Dessert Chef", "image": "restaurant/images/staff_5.svg", "bio": "Specializes in artisanal Indian mithai, payasams, and seasonal plated desserts."},
    {"name": "Priyadharshini S", "designation": "Hospitality & Operations Lead", "image": "restaurant/images/staff_6.svg", "bio": "Coordinates table reservations, customer relations, and quality assurance."},
]
```

## OUTPUT

### 1. Home Page
![Home Page](output/home.png)

### 2. Menu Page (12 Dishes)
![Menu Page](output/menu.png)

### 3. Administration Page (6 Team Members)
![Administration Page](output/administration.png)

### 4. Contact Us Page
![Contact Us Page](output/contact.png)

## RESULT

The program for designing a multi-page Restaurant website (**Spice & Ember**) using hand-written HTML, CSS, and Django templates is completed successfully.
