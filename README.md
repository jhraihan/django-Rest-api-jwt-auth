# LMS Backend API 🚀

A robust backend service for a Learning Management System built with Django and Django REST Framework (DRF). This project provides RESTful endpoints for managing students, teachers, courses, and enrollments, secured with JSON Web Tokens (JWT).

## 🌟 Features

* **Custom Authentication:** Secure login system using phone numbers and passwords via SimpleJWT.
* **Role Management:** Dedicated data models for Students and Teachers.
* **Course & Enrollment Tracking:** Relational database design mapping students to their enrolled courses.
* **RESTful Architecture:** Utilizes DRF ViewSets for standard CRUD operations and custom APIViews for authentication.
* **Database Integration:** Configured for MySQL.

## 🛠️ Tech Stack

* **Framework:** Python, Django, Django REST Framework
* **Authentication:** djangorestframework-simplejwt
* **Database:** MySQL
