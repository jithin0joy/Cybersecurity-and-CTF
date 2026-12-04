#include<stdio.h>

int optimal(int x)
{
    if (x>0)
        x--;
    else if(x<0)
        x++;
    return x;
}

int main()
{
    int a,b,c,n,sum = 0;
    scanf("%d",&a);
    scanf("%d",&b);
    scanf("%d",&c);
    scanf("%d",&n);
    while(n--)
    {
        if(a==0)
        {
            if(b >= c)
            {sum += b;
            b = optimal(b);}

            else if(c >= b)
            {sum += c;
            c = optimal(c);}
        }
        else if(b==0)
        {
            if(a >= c)
            {sum += a;
             a = optimal(a);}

            else if(c >= a)
            {sum += c;
            c = optimal(c);}
        }
        else if(c==0)
        {
            if(b >= a)
            {sum += b;
             b = optimal(b);}

            else if(a >= b)
            {sum += a;
             a = optimal(a);}
        }
        else
        {
            if( a>= b && a >= c )
            {sum += a;
             a = optimal(a);}

            else if( b >= a && b >= c )
            {sum += b;
             b = optimal(b);}

            else if( c >= a && c >= b )
            {sum += c;
             c = optimal(c);}
        }
    }
    printf("%d",sum);
    return 0;   
}