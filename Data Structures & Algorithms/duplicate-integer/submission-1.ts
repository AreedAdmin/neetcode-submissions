class Solution {
    /**
     * @param {number[]} nums
     * @return {boolean}
     */
    hasDuplicate(nums: number[]): boolean {

        let seen = new Set<number>(nums)

        if(seen.size != nums.length){
            return true
        }

        return false
        
    }
}
