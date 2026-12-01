What is a status code?
A three-digit number the server sends back to say how the request went, before you look at any data. The first digit tells you the category: 2xx means success, 4xx means you made a mistake, and 5xx means the server had a problem.

200 OK: the request worked. You got this with your real username.
404 Not Found: the thing you asked for doesn't exist. You got this with the fake username.
Others you'll meet: 401 (missing or wrong API key), 429 (too many requests, slow down) and 500 (the server broke).

What is a header? 
Extra information sent along with a request or response, about the message rather than the data itself, like the details written on the outside of an envelope.

From today: X-RateLimit-Remaining told you how many requests you had left this hour, out of 60.
Content-Type: application/json told you the data was in JSON format.
Later, you'll send your API key to the LLM services in a header.

What is a JSON body?
The actual data in the response, written in JSON, a text format of key-value pairs in { } and lists in [ ]. Python's response.json() turns it into dictionaries and lists you can work with. Today, the body was a list of repos, each a dictionary with fields like "name" and "stargazers_count".

A one-line way to remember all three: the status code says whether it worked, the headers describe the message, and the body is the content.