# Flask REST API Engine

## Project Description
A simple RESTful API developed using Python and Flask.
It accepts raw JSON payloads and provides GET and POST operations.

## Features
- GET all items
- GET item by ID
- POST new items
- JSON request and response
- Input validation
- Error handling
- HTTP status codes

## Technologies Used
- Python
- Flask
- REST API
- JSON

## Installation

Install dependencies:

pip install -r requirements.txt

## Run Project

python app.py

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | Home |
| GET | /items | Get all items |
| GET | /items/1 | Get item by ID |
| POST | /items | Add new item |

## POST JSON Example

{
    "name": "Python Book",
    "price": 450
}

## Author
Aditya Zunjare