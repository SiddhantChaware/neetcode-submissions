class Solution {
    public String minWindow(String s, String t) {
        if(t.length() > s.length()){
            return "";
        }

        int[] tfreq = new int[128];
        int[] sfreq = new int[128];
        int minlen = Integer.MAX_VALUE;
        int startidx = 0;
        int matchtotal = 0;

        for(int i = 0;i < t.length();i++){
            char ch = t.charAt(i);
            if(tfreq[ch] == 0){
                matchtotal++;
            }
            tfreq[ch]++;
        }

        int left = 0;
        int match = 0;
        for(int right = 0;right < s.length();right++){
            char rch = s.charAt(right);
            sfreq[rch]++;
            if(sfreq[rch] == tfreq[rch]){
                match++;
            }   

            while(matchtotal == match){
                char lch = s.charAt(left);
                if(sfreq[lch] == tfreq[lch]){
                    match--;
                }
                if((right-left+1) < minlen){
                    minlen = Math.min((right-left+1),minlen);
                    startidx = left;
                }
                sfreq[lch]--;
                left++;
            }
        }
        return minlen == Integer.MAX_VALUE ? "" : s.substring(startidx,startidx+minlen);

    }
}
