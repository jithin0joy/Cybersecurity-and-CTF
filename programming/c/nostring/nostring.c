#include<stdio.h>
 
int main() {
   char str1[500], str2[500];
   int i,j;
 
   gets(str1);
   gets(str2);
 
   i = 0;
   j = 0;
   while (str1[i] != '\0')
      i++;
   while (str2[j] != '\0')
      j++;
   if (i > j)
      printf("Second");
   else if (i < j)
      printf("First");
   else
      printf("Equal");
 
   return (0);
}