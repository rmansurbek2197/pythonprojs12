class WordFrequencyAnalyzer:
    def __init__(self, text):
        self.text = text
        self.word_count = {}

    def calculate_word_frequency(self):
        words = self.text.split()
        for word in words:
            word = word.lower()
            if word in self.word_count:
                self.word_count[word] += 1
            else:
                self.word_count[word] = 1

    def get_word_frequency(self):
        return self.word_count

    def get_most_frequent_word(self):
        most_frequent_word = max(self.word_count, key=self.word_count.get)
        return most_frequent_word, self.word_count[most_frequent_word]

    def get_least_frequent_word(self):
        least_frequent_word = min(self.word_count, key=self.word_count.get)
        return least_frequent_word, self.word_count[least_frequent_word]

class TextProcessor:
    def __init__(self, text):
        self.text = text
        self.analyzer = WordFrequencyAnalyzer(text)

    def process_text(self):
        self.analyzer.calculate_word_frequency()
        word_frequency = self.analyzer.get_word_frequency()
        most_frequent_word = self.analyzer.get_most_frequent_word()
        least_frequent_word = self.analyzer.get_least_frequent_word()
        return word_frequency, most_frequent_word, least_frequent_word

def main():
    text = "Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua."
    text_processor = TextProcessor(text)
    word_frequency, most_frequent_word, least_frequent_word = text_processor.process_text()
    print("Word Frequency:", word_frequency)
    print("Most Frequent Word:", most_frequent_word)
    print("Least Frequent Word:", least_frequent_word)

if __name__ == "__main__":
    main()

def test_word_frequency_analyzer():
    text = "Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua."
    analyzer = WordFrequencyAnalyzer(text)
    analyzer.calculate_word_frequency()
    word_frequency = analyzer.get_word_frequency()
    assert len(word_frequency) > 0
    assert analyzer.get_most_frequent_word()[1] > 0
    assert analyzer.get_least_frequent_word()[1] > 0

def test_text_processor():
    text = "Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua."
    processor = TextProcessor(text)
    word_frequency, most_frequent_word, least_frequent_word = processor.process_text()
    assert len(word_frequency) > 0
    assert most_frequent_word[1] > 0
    assert least_frequent_word[1] > 0

test_word_frequency_analyzer()
test_text_processor()