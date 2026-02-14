from typing import List

# Time Complexity O(n) - Space Complexity O(n)
def hasDuplicate(nums: List[int]) -> bool:
    return len(set(nums)) != len(nums)


# Time Complexity O(n) - Space Complexity O(1)
def isAnagram(s: str, t: str) -> bool:
    hashmap = {}
    for char in s:
        hashmap[char] = hashmap.get(char, 0) + 1
    for char in t:
        hashmap[char] = hashmap.get(char, 0) - 1

    for val in hashmap.values():
        if (val != 0):
            return False
    return True


# Time Complexity O(n) - Space Complexity O(n)
def twoSum(nums: List[int], target: int) -> List[int]:
    hashmap = {}
    for i, num in enumerate(nums):
        if (target - num) in hashmap:
            return [hashmap.get(target - num), i]
        else:
            hashmap[num] = i


# Time Complexity O(n · k log k) - Space Complexity O(n · k)
def groupAnagrams(strs: List[str]) -> List[List[str]]:
    hashmap = {}
    for word in strs:
        sorted_word = str(sorted(word))
        hashmap[sorted_word] = []
        if (len(hashmap[sorted_word]) != 0):
            hashmap[sorted_word] = list(hashmap.get(sorted_word)).append(word)
        else:
            hashmap[sorted_word] = word

        return list(hashmap.items())


# Time Complexity O(n · k log k) - Space Complexity O(n · k)
def groupAnagrams(strs: List[str]) -> List[List[str]]:
    hashmap = {}
    for word in strs:
        key = str(sorted(word))
        if key not in hashmap:
            hashmap[key] = []
        hashmap[key].append(word)
    return list(hashmap.values())


# Time Complexity O(n log n) - Space Complexity O(n)
def topKFrequent(nums: List[int], k: int) -> List[int]:
    hashmap = {}
    for num in nums:
        hashmap[num] = hashmap.get(num, 0) + 1

    return list(dict(sorted(hashmap.items(), key=lambda x: x[1], reverse=True)).keys())[:k]


def encode(strs: List[str]) -> str:
    encoder = "#"
    string = ""
    for word in strs:
        string += str(len(word)) + encoder + word

    return string


def decode(s: str) -> List[str]:
    i = 0
    words = []
    while i < len(s):
        j = i
        while (s[j] != "#"):
            j += 1
        size = int(s[i:j])
        words.append(s[j + 1:j + 1 + size])
        i = j + 1 + size

    return words


# def productExceptSelf(self, nums: List[int]) -> List[int]:
# print(hasDuplicate([1, 2, 3, 4]))
# print(isAnagram('racecar', 'carrace'))
# print(twoSum([1, 2, 3, 4], 5))
# print(groupAnagrams(["act","pots","tops","cat","stop","hat"]))
# print(topKFrequent([1,2,2,3,3,3], 2))
# print(encode(["hello", "ana"]))
# print(decode(encode(["hello", "ana"])))
