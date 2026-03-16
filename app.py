from flask import Flask, jsonify, request

app = Flask(__name__)

class Event:
    def __init__(self, id, title):
        self.id = id
        self.title = title

    def to_dict(self):
        return {"id": self.id, "title": self.title}

events = [
    Event(1, "Tech Meetup"),
    Event(2, "Python Workshop")
]

# helper to find event by id
def find_event(id):
    return next((e for e in events if e.id == id), None)

@app.route("/events", methods=["POST"])
def create_event():
    # Task 2 get the incoming JSON data
    data = request.get_json()

    # Task 3 validate the data
    if not data or 'title' not in data:
        return jsonify({"error": "title is required"}), 400

    # Task 4 create event, append to list, return it
    new_id = max(e.id for e in events) + 1 if events else 1
    new_event = Event(new_id, data['title'])
    events.append(new_event)
    return jsonify(new_event.to_dict()), 201

@app.route("/events/<int:event_id>", methods=["PATCH"])
def update_event(event_id):
    # Task 2 find the event
    event = find_event(event_id)

    # Task 3 return 404 if not found, validate data
    if not event:
        return jsonify({"error": "event not found"}), 404
    data = request.get_json()
    if not data or 'title' not in data:
        return jsonify({"error": "title is required"}), 400

    # Task 4 update and return
    event.title = data['title']
    return jsonify(event.to_dict()), 200

@app.route("/events/<int:event_id>", methods=["DELETE"])
def delete_event(event_id):
    # Task 2 find the event
    event = find_event(event_id)

    # Task 3 return 404 if not found
    if not event:
        return jsonify({"error": "event not found"}), 404

    # Task 4 remove and confirm
    events.remove(event)
    return "", 204

if __name__ == "__main__":
    app.run(debug=True)
