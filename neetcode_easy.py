from typing import List

def hasDuplicate(nums: List[int]) -> bool:
    return len(nums) != len(set(nums))


def isAnagram(s: str, t: str) -> bool:
    hashmap = {}
    for char in s:
        hashmap[char] = hashmap.get(char, 0) + 1

    for char in t:
        hashmap[char] = hashmap.get(char, 0) - 1
    
    for val in hashmap.values():
        if val != 0:
            return False
    return True

# print(hasDuplicate([1, 2, 3, 4]))
# print(isAnagram('racecar', 'carrace'))
