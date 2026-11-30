import re
from collections import Counter

def count_ip_addresses(log_file):
    ip_pattern = re.compile(
        r'\b(?:\d{1,3}\.){3}\d{1,3}\b'
    )

    ip_counts = Counter()

    try:
        with open(log_file, "r", encoding="utf-8") as file:
            for line in file:
                ips = ip_pattern.findall(line)
                ip_counts.update(ips)

        for ip, count in ip_counts.most_common():
            print(f"{ip}: {count}")

    except FileNotFoundError:
        print(f"Error: File '{log_file}' not found.")
    except OSError as e:
        print(f"Error reading log file: {e}")


count_ip_addresses("access.log")

##--------

import re
import collections from Counter

def count_ip_adderss(log_file):

    id_pattern = re.compile(
        r'\b(?:\d{1,3}\.{3}\d{1,3})\b'
    )

    ip_counts = Counter()

    
    with open(log_file, "r") as file:
        for line in file:
            ips = id_pattern.findall(line)
            ip_counts.update(ips)

    for ip, count in ip_counts.most_common():
        print(f"{ip}: {count}")

##-----
def find_duplicate(items):
    seen = set()
    duplicates = set()

    for item in items:
        if item in seen:
            duplicates.add(item)
        else:
            seen.add(item)

    return list(duplicates)
        
##-----------

import requests

def call_api(url):
    try:
        response = requests.get(url, timeout=5)

        # Raise an exception for HTTP errors (4xx, 5xx)
        response.raise_for_status()

        return response.json()

    except requests.exceptions.Timeout:
        print("Error: API request timed out.")

    except requests.exceptions.ConnectionError:
        print("Error: Unable to connect to the API.")

    except requests.exceptions.HTTPError as e:
        print(f"HTTP error: {e}")

    except requests.exceptions.RequestException as e:
        print(f"API request failed: {e}")

    except ValueError:
        print("Error: Invalid JSON response.")

    return None


url = "https://jsonplaceholder.typicode.com/posts/1"
result = call_api(url)

if result is not None:
    print("API response:", result)

##---------

import request

def call_api(url):
    try:
        response = request.get(url)
        response.raise_for_status()

        return response.json

    except request.exception.Timeout:


#------

import socket 

def check_port(host, port):
    with socket.create_connection((host, port))
        print{f"{host}:{port} is rechable"}
        return True




















