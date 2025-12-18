"""
Solutions: Challenges 08-20 (Strings)
"""

def reverse_words(sentence):
    return ' '.join(sentence.split()[::-1])

def count_vowels(text):
    return sum(1 for c in text.lower() if c in 'aeiou')

def is_palindrome(text):
    cleaned = ''.join(c.lower() for c in text if c.isalnum())
    return cleaned == cleaned[::-1]

def first_non_repeating(text):
    for char in text:
        if text.count(char) == 1:
            return char
    return None

def remove_duplicate_chars(text):
    seen = set()
    result = []
    for char in text:
        if char not in seen:
            seen.add(char)
            result.append(char)
    return ''.join(result)

def compress_string(text):
    if not text:
        return ""
    result = []
    count = 1
    for i in range(1, len(text)):
        if text[i] == text[i-1]:
            count += 1
        else:
            result.append(text[i-1] + str(count))
            count = 1
    result.append(text[-1] + str(count))
    return ''.join(result)

def valid_parentheses(text):
    stack = []
    for char in text:
        if char == '(':
            stack.append(char)
        elif char == ')':
            if not stack:
                return False
            stack.pop()
    return len(stack) == 0

def to_title_case(text):
    return ' '.join(word.capitalize() for word in text.split())

def word_frequency_sorted(text):
    from collections import Counter
    words = text.lower().split()
    freq = Counter(words)
    return sorted(freq.items(), key=lambda x: x[1], reverse=True)

def longest_word(sentence):
    words = sentence.split()
    return max(words, key=len) if words else ""

def create_acronym(phrase):
    return ''.join(word[0].upper() for word in phrase.split())

def caesar_cipher(text, shift):
    result = []
    for char in text:
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')
            shifted = chr((ord(char) - start + shift) % 26 + start)
            result.append(shifted)
        else:
            result.append(char)
    return ''.join(result)

def count_words(text):
    return len(text.split())
