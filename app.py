"""
CodeCraftHub - Course REST API

This Flask application provides CRUD operations for courses.
Course data is stored in a local JSON file called courses.json.

Run the application with:

    python app.py
"""

import json
from datetime import date, datetime, timezone
from pathlib import Path

from flask import Flask, jsonify, request


# Create the Flask application
app = Flask(__name__)

# Store courses.json in the same directory as this app.py file
DATA_FILE = Path(__file__).parent / "courses.json"

# These are the only accepted course status values
VALID_STATUSES = {
    "Not Started",
    "In Progress",
    "Completed",
}


class StorageError(Exception):
    """Raised when there is a problem reading or writing courses.json."""


def create_data_file_if_missing():
    """
    Create courses.json automatically if it does not exist.

    The file starts with an empty JSON list because courses will be
    stored as a list of objects.
    """
    if not DATA_FILE.exists():
        try:
            with open(DATA_FILE, "w", encoding="utf-8") as file:
                json.dump([], file, indent=4)
        except OSError as error:
            raise StorageError(
                f"Unable to create {DATA_FILE.name}: {error}"
            ) from error


def load_courses():
    """
    Read and return all courses from courses.json.

    Returns:
        list: A list of course dictionaries.

    Raises:
        StorageError: If the file cannot be read or contains invalid JSON.
    """
    create_data_file_if_missing()

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            courses = json.load(file)

    except json.JSONDecodeError as error:
        raise StorageError(
            f"{DATA_FILE.name} contains invalid JSON: {error}"
        ) from error

    except OSError as error:
        raise StorageError(
            f"Unable to read {DATA_FILE.name}: {error}"
        ) from error

    # The top-level JSON value should always be a list
    if not isinstance(courses, list):
        raise StorageError(
            f"{DATA_FILE.name} must contain a JSON list"
        )

    return courses


def save_courses(courses):
    """
    Save the provided list of courses to courses.json.

    Args:
        courses (list): Course dictionaries to save.

    Raises:
        StorageError: If the file cannot be written.
    """
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(courses, file, indent=4)

    except OSError as error:
        raise StorageError(
            f"Unable to write to {DATA_FILE.name}: {error}"
        ) from error


def get_next_course_id(courses):
    """
    Generate the next course ID.

    IDs start at 1. If there are no courses, the next ID is 1.
    Otherwise, the next ID is one greater than the highest existing ID.
    """
    if not courses:
        return 1

    highest_id = max(course.get("id", 0) for course in courses)
    return highest_id + 1


def find_course(courses, course_id):
    """
    Find one course by its ID.

    Returns:
        dict or None: The matching course, or None if it was not found.
    """
    for course in courses:
        if course.get("id") == course_id:
            return course

    return None


def validate_course_data(data):
    """
    Validate the data supplied for creating or updating a course.

    Required fields:
        - name
        - description
        - target_date
        - status

    Returns:
        str or None: An error message, or None when the data is valid.
    """
    if not isinstance(data, dict):
        return "Request body must contain a JSON object"

    required_fields = [
        "name",
        "description",
        "target_date",
        "status",
    ]

    # Check for missing fields and empty string values
    missing_fields = []

    for field in required_fields:
        if field not in data:
            missing_fields.append(field)
        elif not isinstance(data[field], str) or not data[field].strip():
            missing_fields.append(field)

    if missing_fields:
        return (
            "Missing or empty required fields: "
            + ", ".join(missing_fields)
        )

    # Check that the status is one of the allowed values
    if data["status"] not in VALID_STATUSES:
        return (
            "Invalid status. Status must be one of: "
            + ", ".join(sorted(VALID_STATUSES))
        )

    # Check that target_date uses the YYYY-MM-DD format
    try:
        parsed_date = date.fromisoformat(data["target_date"])

        # This additional check prevents values such as timestamps
        # from being accepted as a date.
        if parsed_date.isoformat() != data["target_date"]:
            return "target_date must use YYYY-MM-DD format"

    except ValueError:
        return "target_date must use YYYY-MM-DD format"

    return None


def get_json_request_body():
    """
    Read the JSON body from the incoming request.

    Returns:
        dict or None: The decoded JSON object.
    """
    return request.get_json(silent=True)


@app.errorhandler(404)
def handle_not_found(error):
    """Return JSON instead of Flask's default HTML 404 page."""
    return jsonify({
        "error": "The requested endpoint was not found"
    }), 404


@app.errorhandler(405)
def handle_method_not_allowed(error):
    """Return JSON when an HTTP method is not supported."""
    return jsonify({
        "error": "HTTP method not allowed for this endpoint"
    }), 405


@app.get("/api/courses")
def get_all_courses():
    """
    Get all courses.

    Endpoint:
        GET /api/courses
    """
    try:
        courses = load_courses()
        return jsonify(courses), 200

    except StorageError as error:
        return jsonify({"error": str(error)}), 500


@app.post("/api/courses")
def create_course():
    """
    Add a new course.

    Endpoint:
        POST /api/courses

    Example JSON body:
        {
            "name": "Flask REST APIs",
            "description": "Learn how to create REST APIs with Flask.",
            "target_date": "2026-06-30",
            "status": "Not Started"
        }
    """
    data = get_json_request_body()

    if data is None:
        return jsonify({
            "error": "Request body must contain valid JSON"
        }), 400

    validation_error = validate_course_data(data)

    if validation_error:
        return jsonify({"error": validation_error}), 400

    try:
        courses = load_courses()

        new_course = {
            "id": get_next_course_id(courses),
            "name": data["name"].strip(),
            "description": data["description"].strip(),
            "target_date": data["target_date"],
            "status": data["status"],
            "created_at": datetime.now(timezone.utc).isoformat(),
        }

        courses.append(new_course)
        save_courses(courses)

        return jsonify(new_course), 201

    except StorageError as error:
        return jsonify({"error": str(error)}), 500


@app.get("/api/courses/<int:course_id>")
def get_course(course_id):
    """
    Get one course by ID.

    Endpoint:
        GET /api/courses/<id>
    """
    try:
        courses = load_courses()
        course = find_course(courses, course_id)

        if course is None:
            return jsonify({
                "error": f"Course with ID {course_id} was not found"
            }), 404

        return jsonify(course), 200

    except StorageError as error:
        return jsonify({"error": str(error)}), 500

@app.get("/api/courses/stats")
def get_course_statistics():
    """
    Return statistics about all courses.

    Endpoint:
        GET /api/courses/stats
    """
    try:
        courses = load_courses()

        # Count courses for each allowed status.
        # Starting each value at 0 ensures all statuses appear,
        # even when no course currently has that status.
        courses_by_status = {
            "Not Started": 0,
            "In Progress": 0,
            "Completed": 0,
        }

        for course in courses:
            status = course.get("status")

            if status in courses_by_status:
                courses_by_status[status] += 1

        statistics = {
            "total_courses": len(courses),
            "courses_by_status": courses_by_status,
        }

        return jsonify(statistics), 200

    except StorageError as error:
        return jsonify({"error": str(error)}), 500

@app.put("/api/courses/<int:course_id>")
def update_course(course_id):
    """
    Update an existing course.

    PUT replaces the editable course fields. The ID and created_at
    values are preserved automatically.

    Endpoint:
        PUT /api/courses/<id>
    """
    data = get_json_request_body()

    if data is None:
        return jsonify({
            "error": "Request body must contain valid JSON"
        }), 400

    validation_error = validate_course_data(data)

    if validation_error:
        return jsonify({"error": validation_error}), 400

    try:
        courses = load_courses()
        course = find_course(courses, course_id)

        if course is None:
            return jsonify({
                "error": f"Course with ID {course_id} was not found"
            }), 404

        # Update only the fields that users are allowed to change
        course["name"] = data["name"].strip()
        course["description"] = data["description"].strip()
        course["target_date"] = data["target_date"]
        course["status"] = data["status"]

        save_courses(courses)

        return jsonify(course), 200

    except StorageError as error:
        return jsonify({"error": str(error)}), 500


@app.delete("/api/courses/<int:course_id>")
def delete_course(course_id):
    """
    Delete a course by ID.

    Endpoint:
        DELETE /api/courses/<id>
    """
    try:
        courses = load_courses()
        course = find_course(courses, course_id)

        if course is None:
            return jsonify({
                "error": f"Course with ID {course_id} was not found"
            }), 404

        courses.remove(course)
        save_courses(courses)

        return jsonify({
            "message": f"Course with ID {course_id} was deleted"
        }), 200

    except StorageError as error:
        return jsonify({"error": str(error)}), 500


if __name__ == "__main__":
    # debug=True automatically reloads the server when code changes.
    # Do not use debug=True in a production deployment.
    app.run(debug=True)