class Solution {
    public String minWindow(String s, String t) {
        if(t.length() > s.length()){
            return ""; 
        }

        int[] tfreq = new int[128];
        int[] sfreq = new int[128];
        int minlen = Integer.MAX_VALUE;
        int recorded = 0;
        int startidx = 0;
        for(int i = 0;i < t.length();i++){
            char ch = t.charAt(i);
            if(tfreq[ch] == 0){
                recorded++;
            }
            tfreq[ch]++;
        }

        int left = 0;
        int formed = 0;
        for(int right = 0;right < s.length();right++){
            char rch = s.charAt(right);
            sfreq[rch]++;
        
            if(sfreq[rch] == tfreq[rch]){
                formed++;
            }
            while(formed == recorded){
                char lch = s.charAt(left);
                if(sfreq[lch] == tfreq[lch]){
                    formed--;
                }
                int window = right-left+1;
                if(window < minlen){
                    minlen = window;
                    startidx = left;
                }
                left++;
                sfreq[lch]--;
            }
        }
        return minlen == Integer.MAX_VALUE ? "" : s.substring(startidx,startidx+minlen);
    }
}
