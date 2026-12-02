# Flask and Redis Containers Challenge

A visit counter built with Flask and Redis. Docker Compose runs the services together, with NGINX distributing requests across three Flask containers.

## What it does

- `/` displays a welcome message.
- `/count` increases and displays a visit count stored in Redis.
- A named volume keeps the count when containers are replaced.
- Environment variables provide Flask with the Redis connection settings.

## Run the application

From this folder, run:

    docker compose up -d --build --scale website=3

Visit http://localhost:5000 for the welcome page and http://localhost:5000/count for the counter. Refresh `/count` to see the number increase.

To stop and remove the containers without deleting the stored count:

    docker compose down

## What I learned

I used container logs to find a missing Python Redis package, then rebuilt the Flask image. When I scaled Flask, I checked which container answered each request and corrected the NGINX configuration so traffic reached all three copies.
