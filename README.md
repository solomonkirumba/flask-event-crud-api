# Module Lab: Building Full CRUD RESTful APIs with Flask

## Learning Goals

# Event Management API

A simple Flask REST API for managing events using in-memory storage.

## Setup
```bash
pip install flask
python app.py
```

Server runs at `http://localhost:5000`

## Endpoints

### POST /events
Create a new event.

Body:
```json
{ "title": "Hackathon" }
```

Response: `201 Created`
```json
{ "id": 3, "title": "Hackathon" }
```

### PATCH /events/<id>
Update an existing event's title.

Body:
```json
{ "title": "Hackathon 2025" }
```

Response: `200 OK`
```json
{ "id": 1, "title": "Hackathon 2025" }
```

### DELETE /events/<id>
Delete an event.

Response: `200 OK`
```json
{ "message": "event deleted" }
```

## Status Codes

| Code | Meaning |
|------|---------|
| 201 | Event created |
| 200 | Success |
| 400 | Missing or invalid input |
| 404 | Event not found |

## Project Structure
```
├── app.py      # main application
└── README.md   # documentation
```