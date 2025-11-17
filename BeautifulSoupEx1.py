#Beautiful Soup Example 1
#Michael Stefanowitz
#This example uses the find method to extract specific data from html. This example gets the title paragraph and link.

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


title = soup.find('title').text
paragraph = soup.find('p').text
link = soup.find('a')['href']

print("Title:", title)
print("Paragraph:", paragraph)
print("Link:", link)
