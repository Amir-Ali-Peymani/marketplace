# Marketplace: Project Plan

A multi-seller online marketplace. Customers browse and buy products; sellers list and ship their own products.

**Stack:** Vue 3 (Vite, Vue Router, Pinia) · Python FastAPI · MySQL 8 · deployed on a VPS behind Caddy (HTTPS).

---

## 1. Users and roles

| Role | Can do |
|---|---|
| **Visitor** | Browse catalogue, search, view products |
| **Customer** | Everything a visitor can + cart, wishlist, checkout, orders, addresses, reviews |
| **Seller** | Everything a customer can + manage own shop, products, stock, and ship own order items |
| **Admin** | Approve/suspend sellers, manage categories, hide products/reviews |

---

## 2. Screens (version 1)

### Public
- Home / catalogue (product grid, categories)
- Search results (filters: category, price range; sort; pagination)
- Product page (images, price, stock, seller, reviews)
- Register / Login

### Customer
- Cart
- Wishlist
- Checkout (address → review → pay with Stripe)
- Order history and order detail (status per seller)
- Account: profile, addresses

### Seller
- Become a seller (shop name → status `pending` until an admin approves)
- Seller dashboard (sales, orders to ship, low stock)
- My products (list, create, edit, deactivate, images, stock)
- Orders to ship (mark order items as shipped)

### Admin
- Sellers (approve / suspend)
- Categories (create, edit, nest)

---

## 3. Database tables

Money is always `DECIMAL(10,2)`. All tables also have `id` (primary key) and `created_at`.

| Table | Key columns | Notes |
|---|---|---|
| `users` | email (unique), password_hash, role, full_name | role: customer / seller / admin |
| `sellers` | user_id (unique FK), shop_name (unique), status | status: pending / approved / suspended |
| `categories` | name, parent_id (FK → categories, nullable) | Tree of categories |
| `products` | seller_id, category_id, name, description, price, stock, is_active | Never hard-delete: set is_active = false |
| `product_images` | product_id, url, position | |
| `carts` | user_id (unique) | One open cart per user |
| `cart_items` | cart_id, product_id, quantity | unique (cart_id, product_id) |
| `wishlist_items` | user_id, product_id | unique (user_id, product_id) |
| `addresses` | user_id, full_name, street, city, postal_code, country | |
| `orders` | user_id, shipping address **copy**, total, status | status: pending_payment / paid / cancelled / completed |
| `order_items` | order_id, product_id, seller_id, quantity, unit_price, status | Own status: one order can include several sellers who ship separately. unit_price is **copied** at checkout |
| `payments` | order_id, provider_ref, amount, status | provider_ref = Stripe PaymentIntent id |
| `reviews` | user_id, product_id, rating (1–5), comment | unique (user_id, product_id); only buyers of the product |

```
users 1──0..1 sellers 1──* products *──1 categories (self-tree)
users 1──1 carts 1──* cart_items *──1 products
users 1──* wishlist_items *──1 products
users 1──* addresses
users 1──* orders 1──* order_items *──1 products
                │            └──────*──1 sellers
                └──1..* payments
users 1──* reviews *──1 products
products 1──* product_images
```

---

## 4. Build order (one git branch + one pull request each)

| # | Branch | Step | Status |
|---|---|---|---|
| 1 | `project-setup` | Repo, folders, this plan | ✅ |
| 2 | `thin-version` | Show one product from MySQL on a Vue page | ✅ code done (needs MySQL to run) |
| 3 | `deploy` | VPS + Caddy + HTTPS; base page design | ⬜ |
| 4 | `accounts` | Register, login, customer and seller roles | ⬜ |
| 5 | `seller-products` | Create / edit / deactivate products, images, stock | ⬜ |
| 6 | `catalogue` | Product pages, categories, search, filters, pagination | ⬜ |
| 7 | `cart-wishlist` | Cart and wishlist | ⬜ |
| 8 | `checkout-orders` | Checkout and orders | ⬜ |
| 9 | `payments` | Stripe in test mode + verified webhook | ⬜ |
| 10 | `seller-dashboard` | Sales, orders to ship, low stock | ⬜ |
| 11 | `reviews` | Only customers who bought the product | ⬜ |
| 12 | `final-pass` | Tests, database backups, README | ⬜ |

---

## 5. Rules to get right

- **Money:** `DECIMAL(10,2)` in MySQL and `Decimal` in Python. Never `FLOAT`.
- **Prices:** calculate totals on the server. Copy the price into `order_items.unit_price` so old orders never change.
- **Stock:** reduce it inside a transaction with a row lock (`SELECT ... FOR UPDATE`), so two people can't buy the last item.
- **Payments:** mark an order paid **only** from Stripe's signature-verified webhook, never because the browser says so. Never store card numbers (Stripe handles them).
- **Ownership:** tests must prove that seller A can't edit seller B's products, and customer A can't see customer B's orders.
- **Passwords:** hash with Argon2 (or bcrypt).
- **Secrets:** only in `.env` files, which git ignores.
- **Schema changes:** Alembic migrations (from the `accounts` step on), never manual `ALTER TABLE`.

---

## 6. Not in version 1

Real seller payouts · refunds · coupons · chat · live shipping rates · recommendations.

(Payouts add identity checks and legal requirements.)
