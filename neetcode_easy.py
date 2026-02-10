from typing import List

def hasDuplicate(nums: List[int]) -> bool:
    return len(nums) != len(set(nums))


def isAnagram(s: str, t: str) -> bool:
    hashmap = {}
    for character in s:
        hashmap[character] = hashmap.get(character, 0) + 1

    for character in t:
        hashmap[character] = hashmap.get(character, 0) - 1

    for value in hashmap.values():
        if value != 0:
            return False
             
    return True


def twoSum(nums: List[int], target: int) -> List[int]:
    hashmap = {}
    for i, num in enumerate(nums):
        if (target - num) in hashmap:
              return [hashmap.get(target - num), i]
        else:
            hashmap[num] = i


def groupAnagrams(strs: List[str]) -> List[List[str]]:
    hashmap = {}
    for strng in strs:
        str_sort = str(sorted(strng))
        if(str_sort in hashmap):
            hashmap[str_sort] = hashmap.get(str_sort) + ',' + strng
        else:
            hashmap[str_sort] = strng

    anagrams = []
    for value in hashmap.values():
        anagrams.append(value.split(','))
    return anagrams


# GPT - Efficiency version
def groupAnagrams(strs: List[str]) -> List[List[str]]:
    hashmap = {}
    for word in strs:
        count = [0] * 26
        for char in word:
            count[ord(char) - ord('a')] += 1
        key = tuple(count)
        if key not in hashmap:
            hashmap[key] = []
        hashmap[key].append(word)
    return list(hashmap.values())


# def topKFrequent(self, nums: List[int], k: int) -> List[int]:


# print(hasDuplicate([1, 2, 3, 4]))
# print(isAnagram('racecar', 'carrace'))
# print(twoSum([1, 2, 3, 4], 5))
# print(groupAnagrams(["act","pots","tops","cat","stop","hat"]))



