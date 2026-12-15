# LeetCode Solutions

My LeetCode solutions in Python, sorted by difficulty. Every file starts with the problem link, the pattern used and the time/space complexity.

## Structure

```
Easy/     Medium/     Hard/
  <number>-<Problem-Name>.py
```

## Problems

<!-- table:start -->
| # | Problem | Difficulty | Pattern | Big-O | Solution |
|---|---|---|---|---|---|
| 1 | [Two Sum](https://leetcode.com/problems/two-sum/) | Easy | Dict as memory (number → position) | time O(n), space O(n) | [Python](Easy/1-Two-Sum.py) |
| 125 | [Valid Palindrome](https://leetcode.com/problems/valid-palindrome/) | Easy | Two pointers: opposite ends, skip non-alphanumeric | time O(n), space O(1) | [Python](Easy/125-Valid-Palindrome.py) |
| 169 | [Majority Element](https://leetcode.com/problems/majority-element/) | Easy | Dict counter (count, then check values) | time O(n), space O(n) | [Python](Easy/169-Majority-Element.py) |
| 217 | [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) | Easy | Arrays & Hashing (set) | time O(n), space O(n) | [Python](Easy/217-Contains-Duplicate.py) |
| 219 | [Contains Duplicate II](https://leetcode.com/problems/contains-duplicate-ii/) | Easy | Dict as memory (number → last position) | time O(n), space O(n) | [Python](Easy/219-Contains-Duplicate-II.py) |
| 242 | [Valid Anagram](https://leetcode.com/problems/valid-anagram/) | Easy | Dict as counter | time O(n), space O(1) (at most 26 letters per dict) | [Python](Easy/242-Valid-Anagram.py) |
| 344 | [Reverse String](https://leetcode.com/problems/reverse-string/) | Easy | Two pointers (opposite ends) + swap | time O(n), space O(1) | [Python](Easy/344-Reverse-String.py) |
| 383 | [Ransom Note](https://leetcode.com/problems/ransom-note/) | Easy | Dict counter: count the supply, then use it up | time O(n + m), space O(1) (at most 26 letters) | [Python](Easy/383-Ransom-Note.py) |
| 387 | [First Unique Character in a String](https://leetcode.com/problems/first-unique-character-in-a-string/) | Easy | Dict counter + 2nd pass in original order | time O(n), space O(1) (≤ 26 letters) | [Python](Easy/387-First-Unique-Character-in-a-String.py) |
| 771 | [Jewels and Stones](https://leetcode.com/problems/jewels-and-stones/) | Easy | Hash set + counter | time O(n + m), space O(m)   (n = len(stones), m = len(jewels)) | [Python](Easy/771-Jewels-and-Stones.py) |
| 961 | [N-Repeated Element in Size 2N Array](https://leetcode.com/problems/n-repeated-element-in-size-2n-array/) | Easy | Hash set: seen before? | time O(n), space O(n) | [Python](Easy/961-N-Repeated-Element-in-Size-2N-Array.py) |
| 1207 | [Unique Number of Occurrences](https://leetcode.com/problems/unique-number-of-occurrences/) | Easy | Dict counter + set uniqueness check | time O(n), space O(n) | [Python](Easy/1207-Unique-Number-of-Occurrences.py) |
| 1346 | [Check If N and Its Double Exist](https://leetcode.com/problems/check-if-n-and-its-double-exist/) | Easy | Set as memory, two possible partners (double or half) | time O(n), space O(n) | [Python](Easy/1346-Check-If-N-and-Its-Double-Exist.py) |
| 1394 | [Find Lucky Integer in an Array](https://leetcode.com/problems/find-lucky-integer-in-an-array/) | Easy | dict counter + running best (max, start -1) | time O(n), space O(n) | [Python](Easy/1394-Find-Lucky-Integer-in-an-Array.py) |
| 1512 | [Number of Good Pairs](https://leetcode.com/problems/number-of-good-pairs/) | Easy | Brute force, all pairs (i < j) | time O(n²), space O(1) | [Python](Easy/1512-Number-of-Good-Pairs.py) |
| 1684 | [Count the Number of Consistent Strings](https://leetcode.com/problems/count-the-number-of-consistent-strings/) | Easy | Set as memory + subset check | time O(total letters), space O(1) (at most 26 letters) | [Python](Easy/1684-Count-the-Number-of-Consistent-Strings.py) |
| 1748 | [Sum of Unique Elements](https://leetcode.com/problems/sum-of-unique-elements/) | Easy | Dict counter, then read the counts with .items() | time O(n), space O(n) | [Python](Easy/1748-Sum-of-Unique-Elements.py) |
| 1768 | [Merge Strings Alternately](https://leetcode.com/problems/merge-strings-alternately/) | Easy | Two pointers: two words side by side | time O(n + m), space O(n + m) | [Python](Easy/1768-Merge-Strings-Alternately.py) |
| 1832 | [Check if the Sentence Is Pangram](https://leetcode.com/problems/check-if-the-sentence-is-pangram/) | Easy | Dict counter / set, then len | time O(n), space O(1) (≤ 26 letters) | [Python](Easy/1832-Check-if-the-Sentence-Is-Pangram.py) |
| 1941 | [Check if All Characters Have Equal Number of Occurrences](https://leetcode.com/problems/check-if-all-characters-have-equal-number-of-occurrences/) | Easy | Dict counter + len(set(values)) == 1 | time O(n), space O(1) (at most 26 letters) | [Python](Easy/1941-Check-if-All-Characters-Have-Equal-Number-of-Occurrences.py) |
| 2108 | [Find First Palindromic String in the Array](https://leetcode.com/problems/find-first-palindromic-string-in-the-array/) | Easy | Two pointers (compare both ends) | time O(total letters), space O(1) | [Python](Easy/2108-Find-First-Palindromic-String-in-the-Array.py) |
| 2206 | [Divide Array Into Equal Pairs](https://leetcode.com/problems/divide-array-into-equal-pairs/) | Easy | Dict counter: every count must be even | time O(n), space O(n) | [Python](Easy/2206-Divide-Array-Into-Equal-Pairs.py) |
| 2351 | [First Letter to Appear Twice](https://leetcode.com/problems/first-letter-to-appear-twice/) | Easy | Hash set | time O(n), space O(1) (at most 26 letters) | [Python](Easy/2351-First-Letter-to-Appear-Twice.py) |
| 2395 | [Find Subarrays With Equal Sum](https://leetcode.com/problems/find-subarrays-with-equal-sum/) | Easy | Set as memory (sum of each neighbour pair) | time O(n), space O(n) | [Python](Easy/2395-Find-Subarrays-With-Equal-Sum.py) |
| 2441 | [Largest Positive Integer That Exists With Its Negative](https://leetcode.com/problems/largest-positive-integer-that-exists-with-its-negative/) | Easy | Set as memory (partner = -num) + running best | time O(n), space O(n) | [Python](Easy/2441-Largest-Positive-Integer-That-Exists-With-Its-Negative.py) |
| 3289 | [The Two Sneaky Numbers of Digitville](https://leetcode.com/problems/the-two-sneaky-numbers-of-digitville/) | Easy | Dict counter, then read the counts | time O(n), space O(n) | [Python](Easy/3289-The-Two-Sneaky-Numbers-of-Digitville.py) |
<!-- table:end -->

The table is rebuilt from file headers with `python3 scripts/update_readme.py`.
