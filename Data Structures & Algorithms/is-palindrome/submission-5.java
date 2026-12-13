class Solution {
    public boolean isPalindrome(String s) {
        s = s.toLowerCase();
        StringBuilder sb = new StringBuilder();
        for(int i = 0;i < s.length();i++){
            if(!Character.isLetterOrDigit(s.charAt(i))){
                continue;
            }
            sb.append(s.charAt(i));
        }
        
        int start = 0;
        int end = sb.length() - 1;
        while(start < end){
            if(sb.charAt(start) != sb.charAt(end)){
                return false;
            }
            start++;
            end--;
        }
        return true;
    }
}
