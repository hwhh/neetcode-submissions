class Solution {
    /**
     * @param {string[]} strs
     * @return {string[][]}
     */
    groupAnagrams(strs) {
        const res = new Map(); 
        for (let i = 0; i < strs.length; i++){
            const str = strs[i]; 
            const counts = new Array(26); 
            counts.fill(0);
            for (let j = 0; j < str.length; j++){
                counts[str.charCodeAt(j) - 97] += 1;
            }
            const key = counts.join("_");
            if(!res.has(key)){
                res.set(key, []);
            }
            res.get(key).push(str);
        }
        return [...res.values()];

    }
}