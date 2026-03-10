from bs4 import BeautifulSoup
from urllib.request import urlopen
from collections import defaultdict

class SimpleScrapeWithParse():
    def __init__(self, book_url=''):
        if book_url == '':
            raise ValueError('Please enter a book url to scrape')
        page = urlopen(book_url)
        self.raw_html = page.read().decode('utf-8')
        soup = BeautifulSoup(self.raw_html, 'html.parser')
        self._soup = soup

    def parseText(self, start_tag: dict, end_tag: dict):
        start = self._soup.find(**start_tag)
        end = self._soup.find(**end_tag)

        content = []
        for tag in start.find_all_next(string=True):
            parent = tag.parent
            if end in parent.parents or parent == end:
                break
            content.append(tag)
        
        self.text = ''.join(content).replace('\xa0', ' ')

    def generateTransitions(self, words: list, steps: 1 | 2 = 1):
        if steps not in (1, 2):
            raise ValueError("Function only supports single and double steps")
        transition_dict = defaultdict(list)

        for i in range(len(words) - steps):
            if steps == 1:
                current = words[i]
            else:
                current = (words[i], words[i + 1])
            next = words[i + steps]

            transition_dict[current].append(next)

        return dict(transition_dict)