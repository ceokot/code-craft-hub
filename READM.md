# CodeCraftHub

CodeCraftHub is a beginner-friendly REST API built with Python and Flask.

The application helps developers track courses they want to learn. Course data is stored in a simple `courses.json` file instead of a database.

This project is designed for beginners who are learning:

- Python
- Flask
- REST APIs
- HTTP methods
- JSON data
- CRUD operations
- File storage

---

## Features

CodeCraftHub supports the following features:

- Create a new course
- View all courses
- View one course by ID
- Update an existing course
- Delete a course
- Store course data in `courses.json`
- Automatically create `courses.json` if it does not exist
- Automatically generate course IDs
- Automatically generate creation timestamps
- Validate required fields
- Validate dates using the `YYYY-MM-DD` format
- Validate course status values
- Return JSON responses
- Return helpful error messages

Allowed course statuses are:

```text
Not Started
In Progress
Completed
```

---

## Course Fields

Each course contains the following fields:

|
 Field 
|
 Description 
|
|
---
|
---
|
|
`id`
|
 Automatically generated unique ID 
|
|
`name`
|
 Course name 
|
|
`description`
|
 Course description 
|
|
`target_date`
|
 Target completion date 
|
|
`status`
|
 Current learning status 
|
|
`created_at`
|
 Automatically generated creation timestamp 
|

Example course:

```json
{
    "id": 1,
    "name": "Flask REST API Fundamentals",
    "description": "Learn how to build REST APIs using Python and Flask.",
    "target_date": "2026-06-30",
    "status": "Not Started",
    "created_at": "2026-12-11T12:00:00+00:00"
}
```

---

## Requirements

Before installing CodeCraftHub, make sure you have:

- Python 3.9 or newer
- pip
- A terminal or command prompt
- curl, Postman, or another API testing tool

Check your Python version:

```bash
python --version
```

If that command does not work, try:

```bash
python3 --version
```

Check your pip version:

```bash
pip --version
```

---

## Project Structure

```text
codecrafthub/
├── app.py
├── courses.json
├── requirements.txt
└── README.md
```

### `app.py`

Contains the Flask application, API routes, validation logic, and JSON file storage code.

### `courses.json`

Stores course data as a JSON array.

The application creates this file automatically if it does not exist.

Example:

```json
[
    {
        "id": 1,
        "name": "Python Basics",
        "description": "Learn Python programming fundamentals.",
        "target_date": "2026-05-01",
        "status": "Not Started",
        "created_at": "2026-12-11T12:00:00+00:00"
    }
]
```

### `requirements.txt`

Contains the Python packages required by the application.

Example:

```text
Flask==3.0.0
```

### `README.md`

Contains the project documentation and instructions.

---

# Installation

## 1. Download or clone the project

If the project is hosted in Git, clone it with:

```bash
git clone https://github.com/your-username/codecrafthub.git
```

Move into the project directory:

```bash
cd codecrafthub
```

If you created the files manually, open a terminal in the folder containing `app.py`.

---

## 2. Create a virtual environment

A virtual environment keeps this project's packages separate from other Python projects.

### macOS and Linux

```bash
python3 -m venv venv
```

### Windows

```bash
python -m venv venv
```

---

## 3. Activate the virtual environment

### macOS and Linux

```bash
source venv/bin/activate
```

### Windows Command Prompt

```bash
venv\Scripts\activate
```

### Windows PowerShell

```powershell
venv\Scripts\Activate.ps1
```

After activation, your terminal may show `(venv)` at the beginning of the command prompt.

---

## 4. Install dependencies

Install Flask using the requirements file:

```bash
pip install -r requirements.txt
```

If you do not have a `requirements.txt` file, install Flask directly:

```bash
pip install Flask
```

---

# Running the Application

Start the Flask application:

```bash
python app.py
```

On some systems, use:

```bash
python3 app.py
```

You should see a message similar to:

```text
* Running on http://127.0.0.1:5000
```

The API is now available at:

```text
http://127.0.0.1:5000
```

Keep the terminal open while using the API.

To stop the server, press:

```text
Ctrl+C
```

---

## Development Mode

The application uses Flask debug mode during development.

Debug mode automatically reloads the application when code changes.

Do not use debug mode in a production application because it may reveal internal error details.

---

# REST API Basics

REST APIs allow applications to communicate using HTTP requests.

CodeCraftHub uses the following HTTP methods:

|
 Method 
|
 Purpose 
|
|
---
|
---
|
|
`GET`
|
 Read data 
|
|
`POST`
|
 Create data 
|
|
`PUT`
|
 Update data 
|
|
`DELETE`
|
 Delete data 
|

The API uses JSON for requests and responses.

The base URL is:

```text
http://127.0.0.1:5000
```

---

# API Endpoints

|
 Method 
|
 Endpoint 
|
 Description 
|
|
---
|
---
|
---
|
|
`POST`
|
`/api/courses`
|
 Create a course 
|
|
`GET`
|
`/api/courses`
|
 Get all courses 
|
|
`GET`
|
`/api/courses/<id>`
|
 Get one course 
|
|
`PUT`
|
`/api/courses/<id>`
|
 Update a course 
|
|
`DELETE`
|
`/api/courses/<id>`
|
 Delete a course 
|

For example, to access course ID `1`:

```text
/api/courses/1
```

---

## Create a Course

### Endpoint

```text
POST /api/courses
```

### Required fields

- `name`
- `description`
- `target_date`
- `status`

The following fields are generated automatically:

- `id`
- `created_at`

### Example request

```bash
curl -i -X POST http://127.0.0.1:5000/api/courses \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Flask REST API Fundamentals",
    "description": "Learn how to build REST APIs using Python and Flask.",
    "target_date": "2026-06-30",
    "status": "Not Started"
  }'
```

### Successful response

HTTP status:

```text
201 Created
```

Example:

```json
{
    "id": 1,
    "name": "Flask REST API Fundamentals",
    "description": "Learn how to build REST APIs using Python and Flask.",
    "target_date": "2026-06-30",
    "status": "Not Started",
    "created_at": "2026-12-11T12:00:00+00:00"
}
```

The actual `created_at` value will be different.

---

## Get All Courses

### Endpoint

```text
GET /api/courses
```

### Example request

```bash
curl -i http://127.0.0.1:5000/api/courses
```

### Successful response

HTTP status:

```text
200 OK
```

Example:

```json
[
    {
        "id": 1,
        "name": "Flask REST API Fundamentals",
        "description": "Learn how to build REST APIs using Python and Flask.",
        "target_date": "2026-06-30",
        "status": "Not Started",
        "created_at": "2026-12-11T12:00:00+00:00"
    }
]
```

If there are no courses, the response is:

```json
[]
```

---

## Get One Course

### Endpoint

```text
GET /api/courses/<id>
```

### Example request

```bash
curl -i http://127.0.0.1:5000/api/courses/1
```

### Successful response

HTTP status:

```text
200 OK
```

```json
{
    "id": 1,
    "name": "Flask REST API Fundamentals",
    "description": "Learn how to build REST APIs using Python and Flask.",
    "target_date": "2026-06-30",
    "status": "Not Started",
    "created_at": "2026-12-11T12:00:00+00:00"
}
```

---

## Update a Course

### Endpoint

```text
PUT /api/courses/<id>
```

A `PUT` request must include all required course fields.

### Example request

```bash
curl -i -X PUT http://127.0.0.1:5000/api/courses/1 \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Advanced Flask REST APIs",
    "description": "Build and test REST APIs using Flask.",
    "target_date": "2026-08-01",
    "status": "In Progress"
  }'
```

### Successful response

HTTP status:

```text
200 OK
```

```json
{
    "id": 1,
    "name": "Advanced Flask REST APIs",
    "description": "Build and test REST APIs using Flask.",
    "target_date": "2026-08-01",
    "status": "In Progress",
    "created_at": "2026-12-11T12:00:00+00:00"
}
```

The `id` and `created_at` fields are preserved during an update.

---

## Delete a Course

### Endpoint

```text
DELETE /api/courses/<id>
```

### Example request

```bash
curl -i -X DELETE http://127.0.0.1:5000/api/courses/1
```

### Successful response

HTTP status:

```text
200 OK
```

```json
{
    "message": "Course with ID 1 was deleted"
}
```

---

# Testing the API

Start the application first:

```bash
python app.py
```

Then open another terminal window and run the following commands.

## 1. Create a course

```bash
curl -i -X POST http://127.0.0.1:5000/api/courses \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Python Basics",
    "description": "Learn Python programming fundamentals.",
    "target_date": "2026-05-01",
    "status": "Not Started"
  }'
```

Record the `id` returned by the response.

## 2. Get all courses

```bash
curl -i http://127.0.0.1:5000/api/courses
```

## 3. Get one course

Replace `1` with the actual course ID:

```bash
curl -i http://127.0.0.1:5000/api/courses/1
```

## 4. Update a course

```bash
curl -i -X PUT http://127.0.0.1:5000/api/courses/1 \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Python Basics",
    "description": "Learn Python syntax, functions, and classes.",
    "target_date": "2026-05-15",
    "status": "In Progress"
  }'
```

## 5. Delete a course

```bash
curl -i -X DELETE http://127.0.0.1:5000/api/courses/1
```

## 6. Confirm deletion

```bash
curl -i http://127.0.0.1:5000/api/courses/1
```

The final request should return:

```text
404 Not Found
```

---

# Error Testing

## Missing required fields

```bash
curl -i -X POST http://127.0.0.1:5000/api/courses \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Incomplete Course",
    "target_date": "2026-06-30"
  }'
```

Expected status:

```text
400 Bad Request
```

Expected response:

```json
{
    "error": "Missing or empty required fields: description, status"
}
```

---

## Invalid status

```bash
curl -i -X POST http://127.0.0.1:5000/api/courses \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Invalid Status Course",
    "description": "This course has an invalid status.",
    "target_date": "2026-06-30",
    "status": "Started"
  }'
```

Expected status:

```text
400 Bad Request
```

---

## Invalid target date

```bash
curl -i -X POST http://127.0.0.1:5000/api/courses \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Invalid Date Course",
    "description": "This course has an invalid date.",
    "target_date": "30-06-2026",
    "status": "Not Started"
  }'
```

Expected status:

```text
400 Bad Request
```

Expected response:

```json
{
    "error": "target_date must use YYYY-MM-DD format"
}
```

---

## Course not found

```bash
curl -i http://127.0.0.1:5000/api/courses/9999
```

Expected status:

```text
404 Not Found
```

Expected response:

```json
{
    "error": "Course with ID 9999 was not found"
}
```

---

## Invalid JSON

```bash
curl -i -X POST http://127.0.0.1:5000/api/courses \
  -H "Content-Type: application/json" \
  -d '{"name": "Invalid JSON"'
```

Expected status:

```text
400 Bad Request
```

---

# HTTP Status Codes

|
 Status code 
|
 Meaning 
|
|
---:
|
---
|
|
`200 OK`
|
 The request completed successfully 
|
|
`201 Created`
|
 A new course was created 
|
|
`400 Bad Request`
|
 The request data is invalid or incomplete 
|
|
`404 Not Found`
|
 The course or endpoint does not exist 
|
|
`405 Method Not Allowed`
|
 The HTTP method is not supported 
|
|
`500 Internal Server Error`
|
 The server could not read or write the JSON file 
|

---

# Trailing Slash URLs

The standard collection endpoint is:

```text
/api/courses
```

Depending on the route definitions in `app.py`, the trailing-slash version may also work:

```text
/api/courses/
```

Test it with:

```bash
curl -i http://127.0.0.1:5000/api/courses/
```

If it returns:

```json
{
    "error": "The requested endpoint was not found"
}
```

use:

```bash
curl -i http://127.0.0.1:5000/api/courses
```

To support both URLs, define the route like this:

```python
@app.get("/api/courses")
@app.get("/api/courses/")
def get_all_courses():
    ...
```

The course-specific endpoint must include an ID:

```text
/api/courses/1
```

---

# How JSON Storage Works

CodeCraftHub does not use a database.

Instead, it stores courses in `courses.json`.

The application follows these steps:

1. Open `courses.json`.
2. Read the JSON data.
3. Convert the JSON into Python objects.
4. Add, update, or delete a course.
5. Save the updated data back to the file.
6. Return a JSON response.

The basic process looks like this:

```python
courses = load_courses()
courses.append(new_course)
save_courses(courses)
```

This approach is useful for learning and small projects.

However, a JSON file is not recommended for a large production application because:

- Multiple users may overwrite each other's changes.
- File access is slower than a database.
- Searching and filtering becomes harder.
- There is no built-in user management.
- There are fewer data protection features.

For larger projects, consider using SQLite, PostgreSQL, or another database.

---

# Troubleshooting

## Flask is not installed

If you see:

```text
ModuleNotFoundError: No module named 'flask'
```

Install Flask:

```bash
pip install Flask
```

Or install from the requirements file:

```bash
pip install -r requirements.txt
```

---

## The `python` command is not found

Try:

```bash
python3 app.py
```

On Windows, you can also try:

```bash
py app.py
```

---

## The server is not running

If curl reports a connection error, start the server:

```bash
python app.py
```

Make sure the terminal displays:

```text
Running on http://127.0.0.1:5000
```

---

## Port 5000 is already in use

Another application may already be using port 5000.

Change the port in `app.py`:

```python
if __name__ == "__main__":
    app.run(debug=True, port=5001)
```

Then use:

```text
http://127.0.0.1:5001
```

For example:

```bash
curl http://127.0.0.1:5001/api/courses
```

---

## `courses.json` is missing

The application should create this file automatically.

If necessary, create it manually in the same directory as `app.py` with this content:

```json
[]
```

---

## `courses.json` contains invalid JSON

Make sure the file contains valid JSON.

An empty course list should look like this:

```json
[]
```

Common JSON mistakes include:

- Missing commas
- Missing quotation marks
- Using single quotes instead of double quotes
- Adding a comma after the final property
- Missing a closing bracket or brace

---

## The API returns `404 Not Found`

Check the URL carefully.

Correct:

```text
http://127.0.0.1:5000/api/courses
```

Correct course URL:

```text
http://127.0.0.1:5000/api/courses/1
```

Incorrect if requesting a specific course:

```text
http://127.0.0.1:5000/api/courses/
```

The last URL does not include a course ID.

---

## The API returns `400 Bad Request`

Check that:

- The request contains valid JSON.
- The `Content-Type` header is included.
- All required fields are present.
- Required fields are not empty.
- The status is valid.
- The date uses the `YYYY-MM-DD` format.

Valid payload:

```json
{
    "name": "Flask APIs",
    "description": "Learn Flask REST API development.",
    "target_date": "2026-06-30",
    "status": "Not Started"
}
```

---

## Changes are not appearing

Check that:

1. You are using the correct port.
2. You restarted the application after changing code.
3. You are checking the correct `courses.json` file.
4. The API request returned a successful status code.
5. You started the application from the expected project directory.

---

# Important Notes

- This project does not include authentication.
- Anyone who can access the API can modify or delete courses.
- The JSON file is intended for learning and small local projects.
- The application is not designed for many users writing at the same time.
- Do not use Flask debug mode in production.
- Back up `courses.json` if the data is important.
- Use a database for a larger production application.

---

# Possible Improvements

After learning the basics, you could improve CodeCraftHub by adding:

- A web-based user interface
- Search functionality
- Course filtering by status
- Pagination
- Automated tests with pytest
- SQLite database storage
- User authentication
- Course categories
- Difficulty levels
- Progress percentages
- Notes and bookmarks
- Course completion reminders

---

# Learning Goals

By completing this project, you will practice:

- Creating Flask routes
- Designing REST API endpoints
- Using HTTP methods
- Sending JSON request bodies
- Returning JSON responses
- Using HTTP status codes
- Validating input
- Reading and writing files with Python
- Handling errors
- Working with resource IDs
- Building CRUD functionality
