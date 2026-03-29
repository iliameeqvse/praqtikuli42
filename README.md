# Django REST Framework API (Advanced Features)

ეს პროექტი არის **Cinema API**, რომელიც აგებულია Django + DRF-ზე და მოიცავს:

- CRUD ოპერაციებს ყველა მოდელისთვის
- Router-ებით URL გენერაციას
- Pagination-ს
- Filtering + Search + Ordering-ს
- Throttling-ს (anon/user + custom burst)
- Token Authentication-ს

## მოდელები

- **Genre** — ფილმის ჟანრი
- **Movie** — ფილმი (ManyToMany კავშირი Genre-თან)
- **Review** — შეფასება (ForeignKey Movie-ზე და User-ზე)

## გაშვება

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Endpoint-ები

- `GET/POST /api/genres/`
- `GET/POST /api/movies/`
- `GET/POST /api/reviews/`
- `POST /api/token/` (token authentication)

## Filtering/Search/Ordering მაგალითები

- ფილტრაცია: `/api/movies/?genres=1`
- ძიება: `/api/movies/?search=action`
- დალაგება: `/api/movies/?ordering=release_date`

## Pagination

Default pagination არის PageNumberPagination (`PAGE_SIZE = 5`).

## Throttling

- Anon: `20/hour`
- Auth user: `200/hour`
- Custom review burst: `10/minute`

API შეგიძლიათ შეამოწმოთ Postman-ით ან DRF browsable API-ით.
