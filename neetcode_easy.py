from typing import List

# Time Complexity O(n) - Space Complexity O(n)
def hasDuplicate(nums: List[int]) -> bool:
    return len(nums) != len(set(nums))


# Time Complexity O(n) - Space Complexity O(1)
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


# GPT - Efficiency version # Time Complexity O(n · k) - Space Complexity O(n · k)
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


# Time Complexity O(n log n) - Space Complexity O(n)
def topKFrequent(nums: List[int], k: int) -> List[int]:
    hashmap = {}
    for num in nums:
        hashmap[num] =  hashmap.get(num, 0) + 1
    sorted_hash = dict(sorted(hashmap.items(), key=lambda x: x[1], reverse=True))
    return list(sorted_hash.keys())[:k]


# GPT - Efficiency version # Time Complexity O(n) - Space Complexity O(n)
def topKFrequent(nums: List[int], k: int) -> List[int]:
    hashmap = {}
    for num in nums:
        hashmap[num] = hashmap.get(num, 0) + 1
    
    buckets = [[] for _ in range(len(nums) + 1)]
    for num, freq in hashmap.items():
        buckets[freq].append(num)
    
    result = []
    for i in range(len(buckets) - 1, 0, -1):  # walk backwards
        for num in buckets[i]:
            result.append(num)
            if len(result) == k:
                return result



# print(hasDuplicate([1, 2, 3, 4]))
# print(isAnagram('racecar', 'carrace'))
# print(twoSum([1, 2, 3, 4], 5))
# print(groupAnagrams(["act","pots","tops","cat","stop","hat"]))
# print(topKFrequent([1,2,2,3,3,3], 2))



