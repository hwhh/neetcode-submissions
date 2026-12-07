class Solution {
    /**
     * @param {number[]} nums
     * @param {number} k
     * @return {number[]}
     */
    topKFrequent(nums, k) {
        const freq = new Map();
        for (const n of nums) freq.set(n, (freq.get(n) ?? 0) + 1);

        // Bucket sort by frequency: index = frequency
        const buckets = Array.from({ length: nums.length + 1 }, () => []);
        for (const [n, f] of freq) buckets[f].push(n);

        // Collect top-k from highest frequency down
        const res = [];
        for (let i = buckets.length - 1; i >= 0 && res.length < k; i--) {
            const bucket = buckets[i];
            for (let j = 0; j < bucket.length && res.length < k; j++) {
            res.push(bucket[j]);
            }
        }
        return res;

    }
}
