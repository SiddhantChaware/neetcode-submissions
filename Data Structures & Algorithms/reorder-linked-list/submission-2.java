/**
 * Definition for singly-linked list.
 * public class ListNode {
 *     int val;
 *     ListNode next;
 *     ListNode() {}
 *     ListNode(int val) { this.val = val; }
 *     ListNode(int val, ListNode next) { this.val = val; this.next = next; }
 * }
 */

class Solution {
    public ListNode reverse(ListNode head){
        ListNode prev = null;
        ListNode curr = head;
        while(curr != null){
            ListNode next = curr.next;
            curr.next = prev;
            prev = curr;
            curr = next;
        }
        return prev;
    }

    public void reorderList(ListNode head) {
        ListNode fast = head;
        ListNode slow = head;
        while(fast != null && fast.next != null){
            fast = fast.next.next;
            slow = slow.next;
        }    
        ListNode head2 = reverse(slow.next);
        slow.next = null;

        ListNode head1 = head;
        while(head2 != null){
            ListNode temp1 = head1.next;
            ListNode temp2 = head2.next;

            head2.next = temp1;
            head1.next = head2;

            head1 = temp1;
            head2 = temp2;
        }
    }
}
