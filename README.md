# MerchMania

A creator-focused merch e-commerce store, built as a personal side project.

## About

MerchMania is a two-sided merch marketplace (think creator/artist merch stores like
Kurzgesagt or LTT) where **artists** can register, onboard, and list products, and
**customers** can browse a catalog, search, manage a cart, and check out.

I built this **only to learn how to make proper websites and to experiment with
backend development** — it is not a commercial product and has never been (and won't
be) deployed. I started from a basic Django tutorial and then, using AI and various
resources around the internet, gradually expanded it well beyond the tutorial's scope:
a multi-app architecture, role-based flows, a tagging/search system, a cart with AJAX,
and a checkout/order pipeline.

## Features

- **Multi-app Django architecture** — `store`, `cart`, `payment`, `order`, `artist`, `adminuser`
- **Two roles** — artist/seller accounts (register, add products, admin panel) and customer accounts
- **Product catalog** — categories, tags, sizes, multiple images per product, sale/limited-drop badges, star ratings
- **Search & discovery** with search-query tracking
- **Session-based cart** with AJAX "add to cart" (no page reload)
- **Checkout flow** — confirm details → confirm order → make payment → order tracking
- **Engagement metrics** — view/load/cart counters updated with atomic `SELECT … FOR UPDATE` transactions
- Custom Bootstrap 5 theme on a "creamy" palette

## Screenshots

### Browsing & discovery

| Home | Categories | Category listing |
|------|------------|------------------|
| ![Home page with Best Picks and Most Viewed](screenshots/01-home.png) | ![Browse by category](screenshots/04-categories.png) | ![T-shirt category listing](screenshots/05-category-tshirts.png) |

| Product detail | Login | Logged-in home |
|----------------|-------|----------------|
| ![Product detail with images, ratings, offers and sizes](screenshots/06-product-detail.png) | ![Login page](screenshots/02-login.png) | ![Personalised home after login](screenshots/03-home-logged-in.png) |

### Cart & checkout flow

| Cart | Confirm details | Confirm order |
|------|-----------------|---------------|
| ![Shopping cart with order summary](screenshots/07-cart.png) | ![Confirm name and contact details](screenshots/08-checkout-details.png) | ![Confirm order with totals](screenshots/09-checkout-order.png) |

| Order placed | Track order |
|--------------|-------------|
| ![Order placed confirmation](screenshots/10-order-placed.png) | ![Track order status](screenshots/11-track-order.png) |

### Artist / seller

| Admin panel | Add product |
|-------------|-------------|
| ![Artist admin panel listing their products](screenshots/12-artist-admin.png) | ![Create new product form with tags](screenshots/13-add-product.png) |

## Tech Stack

- **Backend:** Django 5.1 (Python)
- **Database:** SQLite
- **Frontend:** Django templates, Bootstrap 5, jQuery, Bootstrap Icons
- **Images:** Pillow

## Setup & Run

Requires **Python 3.10+** (developed on 3.13).

### 1. Get the code and open a terminal in the project folder

```bash
cd path/to/MerchMania
```

### 2. Create and activate a virtual environment

**Windows (PowerShell):**
```powershell
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Apply database migrations

The repo already ships with a populated `db.sqlite3`, but run this to be safe:

```bash
python manage.py migrate
```

### 5. Run the development server

```bash
python manage.py runserver
```

Then open **http://127.0.0.1:8000/** in your browser.
The Django admin is available at **http://127.0.0.1:8000/admin/**.

## Logging In

Sample accounts (customers, artists, and an admin) are listed in `passwords.txt`.
Use the **username** (case-sensitive) and the **pass** value to log in. These are
dummy credentials created only for local testing.

## Notes

- This is a **learning project** — `DEBUG = True` and the secret key is hardcoded, so it
  is intended for local use only, never production.
- No payment gateway is actually wired in; the checkout flow is a UI/logic exercise.
