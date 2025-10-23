import time
import requests
from django.core.cache import cache
from django.http import JsonResponse

def fetch_posts(request):
    """
    Fetch posts from external API with caching in Redis.
    Measures time taken with and without Redis.
    """
    cache_key = "posts_data"
    ttl = 120  # cache duration in seconds

    start_time = time.time()
    data = cache.get(cache_key)

    if data:
        source = "redis"
    else:
        response = requests.get("https://jsonplaceholder.typicode.com/posts")
        data = response.json()
        cache.set(cache_key, data, timeout=ttl)
        source = "api"

    end_time = time.time()
    time_taken_ms = round((end_time - start_time) * 1000, 2)

    return JsonResponse({
        "source": source,
        "count": len(data),
        "time_taken": f"{time_taken_ms} ms",
        "data": data  
    })
