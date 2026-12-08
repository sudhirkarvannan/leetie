// ──────────────────────────────────────────────────
// Problem  : 2. Add Two Numbers
// Difficulty: Medium
// Tags     : Linked List, Math, Recursion
// Link     : https://leetcode.com/problems/add-two-numbers/
// Runtime  : 4 ms (beats 31%)
// Memory   : 13384000 (beats 29%)
// Language : c
// Copyright: (c) 2026 sudhirpvt00-cmd. All rights reserved.
// Synced by: leetie
// ──────────────────────────────────────────────────

/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     struct ListNode *next;
 * };
 */
struct ListNode* addTwoNumbers(struct ListNode* l1, struct ListNode* l2) 
{
    struct ListNode dummy;
    dummy.val = 0;
    dummy.next = NULL;

    struct ListNode* curr = &dummy;
    int carry = 0;

    while (l1 != NULL || l2 != NULL || carry !=0)
    {
        int sum = carry;

        if(l1 != NULL)
        {
            sum += l1->val;
            l1 = l1 -> next;
        }
        if (l2 != NULL)
        {
            sum += l2 -> val;
            l2 = l2->next;
        }
        carry = sum / 10;

        struct ListNode* newNode = (struct ListNode*)malloc(sizeof(struct ListNode));
        newNode -> val = sum% 10;
        newNode -> next = NULL;

        curr -> next = newNode;
        curr = curr-> next;
    }
    return dummy.next;
    
}