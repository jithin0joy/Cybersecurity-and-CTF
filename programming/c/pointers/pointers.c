#include<stdio.h>

void sort(int* p,int size)
{
    int i,j,temp;
    for ( i = 0; i < size; i++)
    {
        for( j = i+1; j < size; j++)
        {
            if( *(p+i) > *(p+j))
            {
                temp = *(p+i);
                *(p+i) = *(p+j);
                *(p+j) = temp;
            }
        }
    }

    for ( i = 0; i < size; i++)
        printf("%d\n",*(p+i));
    
}

int main()
{
    int size,i;
    scanf("%d",&size);
    int arr[size];
    for ( i = 0; i < size; i++)
    {
        scanf("%d",&arr[i]);
    }
    sort(arr,size);
    return 0;
}