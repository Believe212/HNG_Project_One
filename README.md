HNG Tech Internship — Stage 0 Task
Backend Wizards: Build a Dynamic Profile Endpoint
📌 Overview

This project was built as part of Stage 0 of the HNG Tech Internship.
The task was to create a RESTful API endpoint that returns profile information along with a dynamic cat fact fetched from a third-party API.

It demonstrates skills in:

Consuming external APIs

Formatting JSON responses

Returning dynamic data

Handling API errors gracefully

Deploying a live backend service

🧠 Task Description

Create a GET endpoint at /me that returns a JSON response in the format below:

{
  "status": "success",
  "user": {
    "email": "believenosak@gmail.com",
    "name": "Believe Nosakhare",
    "stack": "Python/Django"
  },
  "timestamp": "2025-10-15T12:34:56.789Z",
  "fact": "Random cat fact from Cat Facts API"
}

🧩 Requirements

The endpoint must return JSON data with Content-Type: application/json

Fetch random facts from the Cat Facts API

Include a dynamic UTC timestamp in ISO 8601 format

Handle API errors gracefully and return appropriate fallback messages

⚙️ Technologies Used

Python

Django

Requests (for API calls)

JSON

Railway (for deployment)

🚀 Live Demo

🔗 Live URL: https://web-production-f3c30.up.railway.app/me


💡 What I Learned

How to build and deploy a simple REST API
h
Consuming and handling responses from external APIs

Working with JSON data

Managing dynamic timestamps and API errors

Deploying Django projects to production

🏁 Conclusion

This task was a great introduction to building and deploying backend APIs.
It helped strengthen my skills in Python/Django, API integration, and deployment while improving my understanding of real-world backend workflows.
