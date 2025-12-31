import time
from flask import Flask
from redis import Redis

app = Flask(__name__)

# Connect to Redis Database
# NOTE: 'host' must match the service name in docker-compose.yml
# We use the default Redis port 6379
cache = Redis(host='my-redis', port=6379)

def get_hit_count():
    """
    Connects to Redis and increments the visitor counter.
    Retries up to 5 times if the database is busy.
    """
    retries = 5
    while True:
        try:
            return cache.incr('hits')
        except redis.exceptions.ConnectionError as exc:
            if retries == 0:
                raise exc
            retries -= 1
            time.sleep(0.5)

@app.route('/')
def hello():
    """
    The main route of the web application.
    Displays the total number of visits.
    """
    count = get_hit_count()
    return f'<h1>Hello! You have visited this page {count} times.</h1>'

if __name__ == "__main__":
    # Run the Flask app on host 0.0.0.0 (accessible externally)
    app.run(host="0.0.0.0", debug=True)