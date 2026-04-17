import urllib.request
import time

def check_website(url):
    print(f"Initiating ping to: {url} 📡...")
    
    # Start the stopwatch
    start_time = time.time()
    
    try:
        # Knock on the website's door
        response = urllib.request.urlopen(url)
        
        # Stop the stopwatch
        end_time = time.time()
        
        # Calculate the time it took in milliseconds
        response_time_ms = round((end_time - start_time) * 1000, 2)
        
        # Print the results
        print(f"Status: {response.getcode()} OK 🟢")
        print(f"Response Time: {response_time_ms} ms ⚡")
        
    except Exception as e:
        print(f"Target down! Could not reach {url} 🔴")
        print(f"Error details: {e}")

# Let's test it on a reliable target
target_url = "https://www.github.com"
check_website(target_url)