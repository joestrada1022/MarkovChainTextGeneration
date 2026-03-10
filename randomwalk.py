from scraper import SimpleScrapeWithParse
import random, re


def generate(transition_chain: dict, start_word: str | tuple, len=15, steps: 1 | 2 =1):
    if steps not in (1, 2):
        raise ValueError("Function only supports single and double steps")

    result = [start_word] if steps == 1 else list(start_word)
    current = start_word

    for _ in range(len - steps):
        if current in transition_chain and transition_chain[current]:
            next = random.choice(transition_chain[current])
        
            result.append(next)

            if steps == 1:
                current = next
            else:
                current = (current[1], next)
        else:
            break

    return ' '.join(result)


def main():

    start_tag = {'name': 'div', 'id': 'pg-start-separator'}
    end_tag = {'name': 'div', 'id': 'pg-end-separator'}

    url = 'https://www.gutenberg.org/cache/epub/996/pg996-images.html'
    url2 = 'https://www.gutenberg.org/cache/epub/10/pg10-images.html'

    scraper = SimpleScrapeWithParse(url)
    scraper2 = SimpleScrapeWithParse(url)
    

    scraper.parseText(
        start_tag=start_tag,
        end_tag=end_tag
    )

    scraper2.parseText(start_tag=start_tag, end_tag=end_tag)

    # words = scraper.text.split()
    words = re.findall(r"[\w']+|[.,!?;]", scraper.text)
    words2 = re.findall(r"[\w']+|[.,!?;]", scraper2.text)
    words = words + words2

    step1 = scraper.generateTransitions(words)
    step2 = scraper.generateTransitions(words, steps=2)

    sentence1 = generate(step1, 'The', len=50)
    sentence2 = generate(step2, ('This', 'was'), steps=2, len=50)

    print(sentence1)
    print()
    print(sentence2)

if __name__ == '__main__':
    main()