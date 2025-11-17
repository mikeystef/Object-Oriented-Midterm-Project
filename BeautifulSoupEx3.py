#Beautiful Soup Example 3
#Michael Stefanowitz
#This example uses the find_all method to extract everything with <a> tags from html content.
from bs4 import BeautifulSoup

# Example HTML website
html_content = """
<html>
<head>
    <title>Example Page</title>
</head>
<body>
    <div id="content">
        <h1>Example</h1>
        <p>This is an example.</p>
        <a href="https://www.example.com">Visit Example</a>
        <a href="https://www.example.com">Visit Example Again</a>
        <a href="https://www.example.com/about">About Us</a>
        <a href="https://www.example.com/contact">Contact Us</a>
    </div>
</body>
</html>
"""

soup = BeautifulSoup(html_content, 'html.parser')

links = soup.find_all('a')
for link in links:
    print("Link Text:", link.text)
