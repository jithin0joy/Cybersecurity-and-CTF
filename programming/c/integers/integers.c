#include<stdio.h>
#include<stdlib.h>
#include<string.h>

int convert(char *number, int base)
{
    int size = strlen(number)-1;
    char res[size];
    char temp;
    int i = 0;
    //converts char array to integer
    int val = atoi(number);
    //does the base conversion and store it to char array
    while(val > 0)
    {
    if (val % base >= 0 && val % base <= 9) 
		temp = (char)(val % base + '0'); 
	else
		temp = (char)(val % base - 10 + 'A');
    res[i++] = temp;
    val = val / base;
    }
    res[i] = '\0';
    size = i;
    //reverse the array to get it in correct order
    for (i = 0; i < size/2; i++) 
    { 
        temp = res[i]; 
        res[i] = res[size-i-1]; 
        res[size-i-1] = temp; 
    } 
    //returns the integer value of the char array
    return atoi(res);
}

int main()
{
    int base;
    char str[400];
    fgets(str,400,stdin);
    scanf("%d",&base);
    char *ptr = str;
    printf("%d", convert(ptr,base));
    return 0;
}