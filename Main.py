import requests
from bs4 import BeautifulSoup

# Ключевые слова
KEYWORDS = ['дизайн', 'фото', 'web', 'python']

URL = 'https://habr.com/ru/all/'

headers = {
    'User-Agent': (
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) '
        'AppleWebKit/537.36 (KHTML, like Gecko) '
        'Chrome/123.0.0.0 Safari/537.36'
    )
}

response = requests.get(URL, headers=headers)
response.raise_for_status()

soup = BeautifulSoup(response.text, 'html.parser')

articles = soup.find_all('article')

for article in articles:
    # Заголовок
    title_tag = article.find('h2')
    if not title_tag:
        continue

    title = title_tag.get_text(strip=True)

    # Ссылка
    link_tag = title_tag.find('a')
    link = link_tag['href'] if link_tag else ''

    # Дата
    time_tag = article.find('time')
    date = time_tag['datetime'] if time_tag else 'Нет даты'

    # Preview-информация карточки
    preview_parts = []

    # Заголовок
    preview_parts.append(title)

    # Preview-текст статьи
    preview_text = article.find('div', class_='tm-article-body tm-article-snippet__lead')
    if preview_text:
        preview_parts.append(preview_text.get_text(' ', strip=True))

    # Хабы
    hubs = article.find_all('a', class_='tm-publication-hub__link')
    preview_parts.extend(hub.get_text(strip=True) for hub in hubs)

    preview_content = ' '.join(preview_parts).lower()

    # Поиск ключевых слов только в preview
    if any(keyword.lower() in preview_content for keyword in KEYWORDS):
        print(f'{date} – {title} – {link}')