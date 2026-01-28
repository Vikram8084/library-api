\# 📚 Library API – In-Memory Book Inventory Management System



\## Overview



The \*\*Library API\*\* is a RESTful web service built using \*\*FastAPI\*\* that manages a simple in-memory book inventory. It allows users to add, retrieve, search, and delete books without using any external database.



This project was developed as part of a \*\*Fresher Hiring Challenge (Problem 1)\*\* to demonstrate understanding of REST APIs, HTTP methods, FastAPI, and API documentation using Swagger.



---



\## ✨ Features



\* Add new books to the library

\* Retrieve a book by its unique ID

\* Search books by publication year

\* Delete a book by ID

\* In-memory data storage (no database)

\* Interactive API documentation using Swagger UI



---



\## 🛠 Tech Stack



\* \*\*Python 3.10+\*\*

\* \*\*FastAPI\*\*

\* \*\*Uvicorn\*\*

\* \*\*Pydantic\*\*



---



\## 📂 Project Structure



```

library-api/

│

├── main.py              # FastAPI application

├── requirements.txt     # Project dependencies

├── test\_api.py          # Optional API test script

├── screenshots/         # Output screenshots

│   ├── 01\_get\_books\_by\_year.png

│   ├── 02\_add\_book\_post.png

│   ├── 03\_delete\_book.png

│   └── 04\_get\_book\_by\_id.png

└── README.md            # Project documentation

```



---



\## How to Run the Application



\### 1️⃣ Clone the Repository



```bash

git clone <your-github-repo-url>

cd library-api

```



\### 2️⃣ Create Virtual Environment (Optional but Recommended)



```bash

python -m venv venv

source venv/bin/activate   # On Windows: venv\\Scripts\\activate

```



\### 3️⃣ Install Dependencies



```bash

pip install -r requirements.txt

```



\### 4️⃣ Start the Server



```bash

uvicorn main:app --reload

```



\### 5️⃣ Access API Documentation



\* Swagger UI: \[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

\* ReDoc UI: \[http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)



---



\## 🔌 API Endpoints



| Method | Endpoint                  | Description          |

| ------ | ------------------------- | -------------------- |

| POST   | `/books`                  | Add a new book       |

| GET    | `/books`                  | Get all books        |

| GET    | `/books/{id}`             | Get a book by ID     |

| GET    | `/books/search?year=YYYY` | Search books by year |

| DELETE | `/books/{id}`             | Delete a book by ID  |



---



\## 📸 Output Screenshots



\### 1️⃣ Get Books by Year (GET /books/search?year=2024)



This screenshot shows a successful GET request returning a \*\*list of books\*\* filtered by publication year.



!\[Get Books by Year](screenshots/01\_get\_books\_by\_year.png)



---



\### 2️⃣ Add a New Book (POST /books)



This screenshot demonstrates adding a new book to the in-memory library.



!\[Add Book](screenshots/02\_add\_book\_post.png)



---



\### 3️⃣ Delete a Book (DELETE /books/{id})



This screenshot shows deleting a book by its ID and receiving a successful response.



!\[Delete Book](screenshots/03\_delete\_book.png)



---



\### 4️⃣ Get Book by ID (GET /books/{id})



This screenshot shows retrieving a single book using its unique identifier.

!\[Get Book](screenshots/04\_get\_book.png)



---





\## 🧪 Optional Testing Script



An optional `test\_api.py` script is included to demonstrate how the API endpoints can be tested programmatically using Python and the `requests` library. This script was used during development for local testing.



---



\## ⚠️ Notes



\* All data is stored \*\*in memory\*\* and will be reset when the server restarts.

\* This project does not use any external database.



---



\## ✅ Conclusion



This project successfully implements all required functionalities for \*\*Problem 1\*\* of the Fresher Hiring Challenge. It demonstrates REST API design, FastAPI usage, and proper API documentation.



---



👤 \*\*Author\*\*: <Vikram Kumar>



\## License

This project is created for educational purposes as part of the Fresher Hiring Challenge.



