class Solution {
    /**
     * @param {string} s
     * @param {string} t
     * @return {boolean}
     */
    isAnagram(s, t) {
        if(s.length !== t.length){
            return false; 
        }
        
        const s_counter = this.buildMap(s);
        const m_counter = this.buildMap(t);

       for (const key of s_counter.keys()) {
            if(s_counter.get(key) != m_counter.get(key)){
                return false; 
            }
       }
       return true; 
    }


    buildMap(s){

        const counter = new Map(); 
        for (let i = 0; i < s.length; i++){
            const char = s.charAt(i); 
            if (!counter.has(char)){
                counter.set(char, 0);
            }
            counter.set(char, counter.get(char) + 1);
        }
        return counter;
    }
}
