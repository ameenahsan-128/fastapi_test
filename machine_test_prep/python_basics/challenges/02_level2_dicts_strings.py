"""
🟡 LEVEL 2: Dictionary & String Manipulation (15 minutes)

CHALLENGE: Common interview patterns with dictionaries and strings

TASKS:
1. word_frequency(text) - Count word frequency in a string (case-insensitive)
2. merge_dicts(dict1, dict2) - Merge two dicts, summing values for common keys
3. group_by_length(words) - Group words by their length
4. is_anagram(str1, str2) - Check if two strings are anagrams

EXAMPLES:
word_frequency("Hello world hello") -> {"hello": 2, "world": 1}
merge_dicts({"a": 1, "b": 2}, {"b": 3, "c": 4}) -> {"a": 1, "b": 5, "c": 4}
group_by_length(["hi", "hello", "hey", "world"]) -> {2: ["hi"], 3: ["hey"], 5: ["hello", "world"]}
is_anagram("listen", "silent") -> True

⏱️ START YOUR TIMER NOW!
"""

def word_frequency(text):
    """Count frequency of each word (case-insensitive)"""
    text= text.lower().strip().split()
    print(text)
    freq = {}
    for i in text:
        freq[i]= text.count(i)
    return freq    
    


def merge_dicts(dict1, dict2):
    """Merge two dictionaries, summing values for common keys"""
    merged_dict = dict1.copy()
    
    for key,value in dict2.items():
        if key in merged_dict:
            merged_dict[key]=merged_dict[key]+value
        else:
            merged_dict[key]=value
    return merged_dict



def group_by_length(words):
    """Group words by their length"""
    grouped={}
    for word in words:
        if len(word) not in grouped:
            grouped[len(word)]=[]
        grouped[len(word)].append(word)
    return grouped


def is_anagram(str1, str2):
    """Check if two strings are anagrams"""
    counter1 = {}
    counter2 = {}
    for ch in str1:
        if ch in counter1:
            counter1[ch]+=1
        else:
            counter1[ch]=1
    for ch in str2:
        if ch in counter2:
            counter2[ch]+=1
        else:
            counter2[ch]=1

    return counter1==counter2

if __name__ == "__main__":
    print("Testing word_frequency:", word_frequency("Hello world hello"))
    print("Testing merge_dicts:", merge_dicts({"a": 1, "b": 2}, {"b": 3, "c": 4}))
    print("Testing group_by_length:", group_by_length(["hi", "hello", "hey", "world"]))
    print("Testing is_anagram:", is_anagram("listen", "silent"))
