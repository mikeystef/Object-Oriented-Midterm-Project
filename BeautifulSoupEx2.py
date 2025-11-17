#Beautiful Soup Example 2
#Michael Stefanowitz
#This example does the same as exmaple one uses CSS selectors to extract specific data
from bs4 import BeautifulSoup

# Example Html website
html_site = """
<html>
<head>
    <title>Example Page</title>
</head>
<body>
    <div id="content">
        <h1>Example</h1>
        <p>This is an example.</p>
        <a href="https://www.example.com">Visit Example</a>
    </div>
</body>
</html>
"""

soup = BeautifulSoup(html_site, 'html.parser')

title = soup.select_one('title').text
paragraph = soup.select_one('p').text
link = soup.select_one('a')['href']

print("Title:", title)
print("Paragraph:", paragraph)
print("Link:", link)
