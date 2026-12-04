#include<stdio.h>

int main()
{
    int n,i,sum = 0;
    float avg;
    scanf("%d",&n);
    int mark[n];
    for ( i = 0; i < n; i++)
    {
        scanf("%d",&mark[i]);
    }
    for ( i = 0; i < n; i++)
    {
        sum += mark[i]; 
    }
    avg = (float)sum/n;
    if(avg >= 9.5)
        printf("0");
    else
    {
         i= 0;
         while(1)
        {
            sum+=10;
            n++;
            i++;
            avg = (float)sum/n;
            if(avg >= 9.5)
                break;
        }
        printf("%d",i);
    }
return 0;
}