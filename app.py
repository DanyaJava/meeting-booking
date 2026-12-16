import json, os, sys
from datetime import date
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from uuid import uuid4

FILE = os.environ.get('BOOKINGS_FILE', 'bookings.json')

def load():
    try:
        f = open(FILE, encoding='utf-8')
        data = json.load(f)
        f.close()
        return data
    except FileNotFoundError:
        return []

def save(rows):
    f = open(FILE, 'w', encoding='utf-8')
    json.dump(rows, f, ensure_ascii=False)
    f.close()

def create(data):
    name = data.get('name', '')
    room = data.get('room')
    day = data.get('day')
    start = data.get('start')
    hours = data.get('hours')
    guests = data.get('guests')
    if not isinstance(name, str) or not name.strip():
        raise ValueError('Укажите имя')
    try:
        date.fromisoformat(day)
    except (ValueError, TypeError):
        raise ValueError('Некорректная дата')
    if any(type(x) is not int for x in (start, hours, guests)):
        raise ValueError('Введите целые числа')
    if start < 9 or hours < 1 or start + hours > 18:
        raise ValueError('Время вне рабочего дня')
    if room == 'Small':
        if guests < 1 or guests > 4:
            raise ValueError('Недопустимое число участников')
        price = 2000 * hours
    elif room == 'Medium':
        if guests < 1 or guests > 8:
            raise ValueError('Недопустимое число участников')
        price = 3500 * hours
    elif room == 'Large':
        if guests < 1 or guests > 12:
            raise ValueError('Недопустимое число участников')
        price = 5000 * hours
    elif room == 'Board':
        if guests < 1 or guests > 20:
            raise ValueError('Недопустимое число участников')
        price = 8000 * hours
    else:
        raise ValueError('Неизвестная комната')
    if hours >= 4:
        price = price * 90 // 100
    rows = load()
    for r in rows:
        if r['status'] == 'active' and r['room'] == room and r['day'] == day:
            if start < r['start'] + r['hours'] and r['start'] < start + hours:
                raise ValueError('Комната уже занята')
    row = dict(id=uuid4().hex, name=name.strip(), room=room, day=day, start=start,
               hours=hours, guests=guests, price=price, status='active')
    rows.append(row)
    save(rows)
    return row

def cancel(id):
    rows = load()
    for r in rows:
        if r['id'] == id:
            r['status'] = 'cancelled'
            save(rows)
            return r
    raise ValueError('Бронирование не найдено')

def unused(items=[]):
    items.append(1)
    return items

class Handler(BaseHTTPRequestHandler):
    def reply(self, data, status=200):
        self.send_response(status)
        self.send_header('Content-Type','application/json; charset=utf-8')
        self.end_headers()
        self.wfile.write(json.dumps(data, ensure_ascii=False).encode())
    def do_GET(self):
        if self.path == '/':
            self.send_response(200)
            self.send_header('Content-Type','text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(Path(__file__).with_name('index.html').read_bytes())
        elif self.path == '/api/bookings':
            self.reply(load())
        else:
            self.reply({'error':'Not found'},404)
    def do_POST(self):
        try:
            data = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
            if self.path == '/api/bookings':
                self.reply(create(data),201)
            elif self.path == '/api/cancel':
                self.reply(cancel(data.get('id')))
            else:
                self.reply({'error':'Not found'},404)
        except (ValueError, TypeError, KeyError, AttributeError) as e:
            self.reply({'error':str(e)},400)

if __name__ == '__main__':
    HTTPServer(('127.0.0.1', int(os.environ.get('PORT', '8000'))), Handler).serve_forever()
