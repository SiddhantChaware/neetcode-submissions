class Solution {
    public int longestConsecutive(int[] nums) {
        Map<Integer,Boolean> hm = new HashMap<>();
        for(int i = 0;i < nums.length;i++){
            hm.put(nums[i],true);
        }

        for(int i = 0;i < nums.length;i++){
            if(hm.containsKey(nums[i]-1)){
                hm.put(nums[i],false);
            }
        }
        
        int res = 0;
        for(int key : hm.keySet()){
            if(hm.get(key)){
                res = Math.max(res,findLen(key,hm,nums));
            }
        }
        return res;
    }
    public int findLen(int key,Map<Integer,Boolean> hm,int[] nums){
        int ans = 0;
        while(hm.containsKey(key)){
            ans++;
            key++;
        }
        return ans;
    }
}
