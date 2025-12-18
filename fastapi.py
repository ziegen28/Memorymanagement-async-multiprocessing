# fastapi is async so only one threading
#uvicorn server ASGI
#suyc type is like taking the 50 plus request into the core like 10 request will be wait in queue
#but in async the the threading take care of the all the request runs

# 1. What is an ORM?

# ORM stands for Object-Relational Mapping. It’s a way to interact with a database using Python classes and objects instead of writing raw SQL queries. Essentially, it maps database tables → Python classes and rows → objects.
#example:
# user = db.query(User).filter(User.id == 1).first()

# | Feature            | WSGI                     | ASGI                             |
# | ------------------ | ------------------------ | -------------------------------- |
# | Nature             | Synchronous              | Asynchronous + synchronous       |
# | Framework examples | Flask, Django (sync)     | FastAPI, Starlette, Django async |
# | Concurrency        | Blocking, one per worker | Non-blocking, many connections   |
# | WebSocket support  | ❌                        | ✅                                |
# | Server examples    | Gunicorn, uWSGI          | Uvicorn, Hypercorn               |


#redis cache- usde for simple retrival to stop going to the db

# 1. WSGI (Web Server Gateway Interface)

# Synchronous only

# Standard for traditional Python web frameworks like Flask, Django (before async).

# The server (like Gunicorn or uWSGI) talks to your Python app using a blocking request-response model.

# How it works:

# Client makes a request.

# Server passes the request to the WSGI app.

# App processes the request synchronously (blocking).

# App returns the response to the server.

# Server sends the response to the client.

# Limitation:

# Cannot handle many simultaneous long-lived connections efficiently (like WebSockets or async tasks).

# Each request blocks a worker thread/process until it’s done.

# 2. ASGI (Asynchronous Server Gateway Interface)

# Asynchronous-capable

# Modern standard for frameworks like FastAPI, Starlette, Django 3+ (async views).

# Supports HTTP, WebSockets, background tasks.

# Can handle thousands of concurrent connections using async I/O.

# How it works:

# Client makes a request (HTTP/WebSocket).

# ASGI server (like Uvicorn or Hypercorn) dispatches it asynchronously to the app.

# App can await I/O (DB queries, API calls) without blocking other requests.

# Response is sent back.

# Advantages over WSGI:
# Handles async I/O efficiently.

# Supports long-lived connections (WebSockets, SSE).

# Scales well with fewer threads/processes.